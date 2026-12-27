"""Compare the tables and examples of the pages with the source files.

Standard library only: it reads the source as text or as a syntax tree and
never imports the package.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PKG = ROOT / "ovos_utterance_normalizer"
PAGES = [ROOT / "README.md", ROOT / "AGENTS.md", *sorted((ROOT / "docs").glob("*.md"))]
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
errors = []
counts = {}


def check(what, got, want):
    counts[what] = counts.get(what, 0) + 1
    if got != want:
        errors.append(f"{what}: page has {got!r}, source has {want!r}")


def parse(path):
    return ast.parse(path.read_text(encoding="utf-8"))


def blocks(marker):
    """The text after each `<!-- check: marker -->`, up to the next empty line."""
    for page in PAGES:
        for chunk in page.read_text(encoding="utf-8").split(f"<!-- check: {marker} -->")[1:]:
            yield chunk.lstrip("\n")


def rows(marker):
    """The body rows of each marked table, without the backticks."""
    for chunk in blocks(marker):
        lines = chunk.split("\n\n")[0].splitlines()
        yield [[cell.strip().strip("`") for cell in line.strip("|").split("|")] for line in lines[2:]]


def self_get(node):
    """(key, default) for a `self.config.get(key, default)` call."""
    if isinstance(node, ast.Call) and ast.unparse(node.func) == "self.config.get" and len(node.args) == 2:
        return ast.literal_eval(node.args[0]), ast.literal_eval(node.args[1])


def functions(tree):
    return {n.name: n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}


def classes(tree):
    return {n.name: n for n in tree.body if isinstance(n, ast.ClassDef)}


normalizer = parse(PKG / "normalizer.py")
plugin = parse(PKG / "__init__.py")

# NUMBER_LANGUAGES
number_languages = next(ast.literal_eval(n.value.args[0]) for n in normalizer.body
                        if isinstance(n, ast.Assign) and n.targets[0].id == "NUMBER_LANGUAGES")
for chunk in blocks("number-languages"):
    check("number languages", chunk.split("\n")[0].split(", "), sorted(number_languages))
for chunk in blocks("language-count"):
    check("language count", int(chunk.split()[0]), len(number_languages))

# plugin keys and entry point
keys = dict(filter(None, map(self_get, ast.walk(plugin))))
for table in rows("keys"):
    check("keys", {r[0]: json.loads(r[1]) for r in table}, keys)
priority = ast.literal_eval(functions(plugin)["__init__"].args.defaults[-1])
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
group, points = next(iter(project["entry-points"].items()))
name, target = next(iter(points.items()))
for table in rows("entry-point"):
    check("entry point", table, [[group, name, target, str(priority)]])
for page in PAGES:
    text = page.read_text(encoding="utf-8")
    for block in re.findall(r"```json\n(.*?)```", text, re.S):
        section = json.loads(block)["utterance_transformers"]
        check("JSON keys", set(section.get(name, {})) - set(keys) - {"active"}, set())
    for req in re.findall(r"numtag>=[0-9a-z.]+", text):
        check("numtag floor", req, next(d for d in project["dependencies"] if d.startswith("numtag")))

# class of each language tag
branches = []
node = functions(plugin)["get_normalizer"].body[0]
while isinstance(node, ast.If):
    branches.append((node.test.args[0].value, node.body[0].value.func.id))
    node = node.orelse[0] if node.orelse else None


def class_of(tag):
    return next((cls for prefix, cls in branches if tag.startswith(prefix)), "Normalizer")


for table in rows("languages"):
    tags = [r[0] for r in table]
    subtags = {t.split("-")[0] for t in tags}
    covered = {t.split("-")[0] for t in LEADERS}
    others = sorted((set(number_languages) | {p for p, _ in branches}) - covered)
    check("language rows", tags, LEADERS + others)
    for tag, digits, cls in table:
        check("digits of a tag", (tag, digits), (tag, "yes" if tag.split("-")[0] in number_languages else "no"))
        check("class of a tag", (tag, cls), (tag, class_of(tag)))

# settings steps, defaults and symbols
properties = {}
for fn in classes(normalizer)["Normalizer"].body:
    if isinstance(fn, ast.FunctionDef) and fn.name.startswith("should_"):
        key, default = self_get(fn.body[0].value)
        properties[fn.name] = (key, default)
steps = []
for stmt in next(f for f in classes(normalizer)["Normalizer"].body
                 if isinstance(f, ast.FunctionDef) and f.name == "normalize").body:
    if isinstance(stmt, ast.If):
        steps.append(properties[stmt.test.attr])
    elif "replace_words" in ast.unparse(stmt) or "join" in ast.unparse(stmt):
        steps.append(("always", None))
for table in rows("steps"):
    check("steps", [(r[1], None if r[1] == "always" else json.loads(r[2])) for r in table], steps)
symbols = self_get(functions(normalizer)["symbols"].body[0].value)[1]
for chunk in blocks("symbols"):
    check("symbols", chunk.split("\n")[1].split(" "), symbols)

# settings files that a class reads, and the contraction tables
settings = {}
for cls in classes(normalizer).values():
    for code in re.findall(r"/res/(\w+)/normalize\.json", ast.unparse(cls)):
        settings[code] = json.loads((PKG / "res" / code / "normalize.json").read_text(encoding="utf-8"))
for table in rows("settings"):
    check("settings files", [r[0] for r in table], sorted(settings))
    for code, expand, remove, stop, *numbers in table:
        data = settings[code]
        check("flags", (code, expand, remove, stop),
              (code, *(json.dumps(data[k]) for k in ("expand_contractions", "remove_symbols", "remove_stopwords"))))
        check("table sizes", (code, *map(int, numbers)),
              (code, *(len(data[k]) for k in ("contractions", "word_replacements", "stopwords", "articles"))))
for table in rows("contraction-counts"):
    check("contraction counts", {r[0]: int(r[1]) for r in table},
          {code: len(d["contractions"]) for code, d in settings.items() if d["contractions"]})
for table in rows("contractions"):
    for code, word, expansion in table:
        check("contraction", (code, word, expansion), (code, word, settings[code]["contractions"].get(word)))

# Hungarian suffixes
suffixes = next(ast.literal_eval(n.value.args[0]) for n in parse(PKG / "hungarian.py").body
                if isinstance(n, ast.Assign) and n.targets[0].id == "SUFFIXES")
for chunk in blocks("suffixes"):
    check("suffixes", sorted(re.findall(r"`([^`]+)`", chunk.split("\n")[0])), sorted(suffixes))

# examples: each one is an assertion of the unit tests
tests = parse(ROOT / "test" / "unittests" / "test_numbers.py")
asserted = set()


def add_asserts(node, names):
    for call in ast.walk(node):
        if isinstance(call, ast.Call) and ast.unparse(call.func) == "self.assertEqual" \
                and isinstance(call.args[0], ast.Call) and ast.unparse(call.args[0].func) == "normalize":
            try:
                text, lang, want = (eval(compile(ast.Expression(a), "test", "eval"), {}, names)
                                    for a in (*call.args[0].args, call.args[1]))
            except NameError:
                continue
            asserted.add((lang, text, want))


add_asserts(tests, {})
for loop in ast.walk(tests):
    if isinstance(loop, ast.For):
        for word in ast.literal_eval(loop.iter):
            add_asserts(loop, {loop.target.id: word})

for table in rows("examples"):
    for lang, text, want in table:
        check("example row", (lang, text, want, (lang, text, want) in asserted), (lang, text, want, True))

variant_test = ast.unparse(functions(tests)["test_plugin_variants"])
for page in PAGES:
    for block in re.findall(r"```python\n(.*?)```", page.read_text(encoding="utf-8"), re.S):
        for lang, text, want in re.findall(r'get_normalizer\("([^"]+)"\)\.normalize\("([^"]+)"\)\s+# "([^"]+)"', block):
            check("python normalize", (lang, text, want, (lang, text, want) in asserted), (lang, text, want, True))
        call = re.search(r'transform\(\["([^"]+)"\], \{"lang": "([^"]+)"\}\)', block)
        if call:
            text, lang = call.groups()
            check("python transform input", f"transform(['{text}'], {{'lang': '{lang}'}})" in variant_test, True)
            for want in re.findall(r'assert "([^"]+)" in variants', block):
                check("python transform output", f"assertIn('{want}', variants)" in variant_test, True)

for what, number in sorted(counts.items()):
    print(f"compared {number:3d}  {what}")
for error in errors:
    print("FAIL", error)
print(f"test assertions read: {len(asserted)}, comparisons: {sum(counts.values())}, differences: {len(errors)}")
sys.exit(1 if errors else 0)
