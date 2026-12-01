"""The book's Python: expand the `cribs` markers, run the example blocks, check the order, write notebooks.

The contract (also in guides/style-guide.md) has three markers, each on a line of its own:

- ``<!-- cribs: to_number, to_letter -->`` is a name's **home**: it becomes one ``python`` block
  with the imports those names need, then the package's own source of each (``inspect``).
- ``<!-- cribs-elsewhere: chi_squared, gcd -->`` becomes the **Tools from elsewhere** box: one
  line per name (its docstring's first line) linking to its home in the app, then the primer.
- A ``python`` block whose first line is ``import cribs`` is an **example**: it is run at build
  time (each chapter in a fresh namespace, ``random`` seeded, in book order) and its printed
  output is inserted after it as an ``output`` block (```` ```output ````), which the PDF draws
  in its own box and the web edition gets as ``<pre class="output">``.

Every line of every code block of the expanded book (examples, spelled-out homes, outputs,
and any other fenced block) is at most ``MAX_LINE`` (72) characters, so it fits the PDF's code
boxes and pastes as written: a longer line would wrap there, and a wrapped line breaks when
copied. The check names the ``file:line`` of the block, or the marker for a home.

``expand_book`` does all three for every chapter and runs the checks; it raises ``BookError``
listing every problem as ``file:line: message``. The PDF, the web edition, the per-guide PDFs
and the notebooks all read its output, so they never disagree. ``self_check`` runs the whole
step on a tiny fixture book.
"""

from __future__ import annotations

import ast
import contextlib
import inspect
import io
import json
import random
import re
import textwrap
import traceback
from dataclasses import dataclass, field
from pathlib import Path
from types import SimpleNamespace

APP_GUIDES = "https://apps.thorwhalen.com/cryptology/#/guides/"
COLAB = "https://colab.research.google.com/github/thorwhalen/cryptology/blob/main/python/notebooks/"
FIGURES_RAW = "https://raw.githubusercontent.com/thorwhalen/cryptology/main/guides/figures/"
PRIMER_ID = "00-python-for-codebreakers"
SECTION = "With Python"
NOTEBOOK_PREFIX = "book-"  # python/scripts/build_python.py leaves book-*.ipynb to this script
EXAMPLE_FIRST_LINE = "import cribs"
DATA_MODULE = "cribs.data"  # its tables are imported, never spelled out (the design's exception E1)
SEED = 2026  # every chapter's examples start from the same random state, so builds repeat
OUTPUT = "output"  # the info string of a pasted output block: ```output
MAX_LINE = 72  # characters in any line of a code block: what fits the PDF's code boxes

HOME = re.compile(r"^<!--\s*cribs:\s*(.*?)\s*-->\s*$")
ELSEWHERE = re.compile(r"^<!--\s*cribs-elsewhere:\s*(.*?)\s*-->\s*$")
ANY_MARKER = re.compile(r"<!--\s*cribs")
FENCE = re.compile(r"^(```+|~~~+)\s*([\w-]*)")
USES = re.compile(r"\bcribs\.([A-Za-z_]\w*)")
FROM_CRIBS = re.compile(r"^\s*from\s+cribs\s+import\s+\(?([\w\s,]+)\)?", re.M)
CRIBS_CODE = re.compile(r"\bimport\s+cribs\b|\bfrom\s+cribs\s+import\b|\bcribs\.\w")
IDENTIFIER = re.compile(r"^[A-Za-z_]\w*$")

# Standard-library names a Tools from elsewhere box may list: (how to call it, what it does, home chapter).
STDLIB = {
    "Counter": ("collections.Counter", "counts every item: how many of each letter", PRIMER_ID),
    "cycle": ("itertools.cycle", "an endless belt that repeats a list or a key", PRIMER_ID),
    "gcd": ("math.gcd", "the greatest common divisor: the biggest whole number that divides them all", "03"),
    "pow": ("pow(a, -1, 26)", "a's inverse modulo 26: the number that undoes multiplying by a", "03"),
    "product": ("itertools.product", "every combination: every pair of keys, every row of four numbers", "03"),
    "factorial": ("math.factorial", "1 x 2 x 3 x ... x n: the number of orders of n things", "03"),
    "mean": ("statistics.mean", "the average of some numbers", "04"),
    "permutations": ("itertools.permutations", "every order of a few things", "07"),
    "log10": ("math.log10", "the power of 10 that gives a number", "08"),
    "sample": ("random.sample", "some items picked at random, each at most once", "08"),
    "random": ("random.random", "a random decimal number from 0 to 1", "08"),
}


class BookError(Exception):
    """Every problem found in the book's Python, one per line, each as ``file:line: message``."""

    def __init__(self, problems: list[str]):
        self.problems = problems
        super().__init__("\n".join(problems))


@dataclass
class Chapter:
    """One markdown file of the book, in book order."""

    id: str  # the web id: 00-python-for-codebreakers, 04-index-of-coincidence
    path: Path
    text: str
    title: str = ""

    @property
    def primer(self) -> bool:
        return self.id == PRIMER_ID

    @property
    def label(self) -> str:
        """Where a home is, in words: "Guide 04, With Python" or the primer's title."""
        if self.primer:
            return self.title or "Python for codebreakers"
        return f"Guide {self.id[:2]}, {SECTION}" if self.id[:2].isdigit() and self.id[:2] != "00" else self.title

    @property
    def notebook(self) -> str:
        return f"{NOTEBOOK_PREFIX}{self.id}.ipynb"


@dataclass
class Block:
    """A fenced code block: its info string, its code, and where it starts (0-based line index)."""

    info: str
    code: str
    start: int
    end: int  # index of the closing fence

    @property
    def example(self) -> bool:
        return self.info == "python" and self.code.split("\n", 1)[0].strip() == EXAMPLE_FIRST_LINE


@dataclass
class Zone:
    """Where cribs code may appear: the whole primer, or a guide's With Python section."""

    chapter: Chapter
    start: int
    end: int
    elsewhere: list[str] = field(default_factory=list)
    elsewhere_line: int | None = None
    used: dict[str, int] = field(default_factory=dict)  # cribs name -> first line using it
    code: list[str] = field(default_factory=list)


# --- reading a chapter ---------------------------------------------------------------------


def blocks_of(lines: list[str]) -> list[Block]:
    """Every fenced block, closed by the same fence it opened with."""
    out, i = [], 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        fence, j = m.group(1), i + 1
        while j < len(lines) and not lines[j].startswith(fence):
            j += 1
        out.append(Block(m.group(2), "\n".join(lines[i + 1:j]), i, j))
        i = j + 1
    return out


def inside_blocks(blocks: list[Block]) -> set[int]:
    return {i for b in blocks for i in range(b.start, b.end + 1)}


def zones_of(chapter: Chapter, lines: list[str], fenced: set[int]) -> list[tuple[int, int]]:
    """The line ranges where cribs code may appear."""
    if chapter.primer:
        return [(0, len(lines))]
    heads = [i for i, line in enumerate(lines) if i not in fenced and re.match(r"^#{1,2} ", line)]
    out = []
    for k, i in enumerate(heads):
        if lines[i].strip() == f"## {SECTION}":
            out.append((i, heads[k + 1] if k + 1 < len(heads) else len(lines)))
    return out


def names_in(text: str) -> list[str]:
    return [n.strip() for n in text.split(",") if n.strip()]


def cribs_uses(code: str) -> list[str]:
    """The cribs names a block uses, as cribs.X or from cribs import X."""
    found = USES.findall(code)
    for group in FROM_CRIBS.findall(code):
        found += names_in(group)
    return list(dict.fromkeys(found))


# --- marker 1: a home, spelled out from the package's source --------------------------------


def _module_imports(module) -> dict[str, str]:
    """Each name a module imports, with the statement that imports it."""
    out = {}
    for node in ast.parse(inspect.getsource(module)).body:
        if isinstance(node, ast.ImportFrom):
            for a in node.names:
                out[a.asname or a.name] = f"from {node.module} import"
        elif isinstance(node, ast.Import):
            for a in node.names:
                out[a.asname or a.name] = f"import {a.name}"
    return out


def _free_names(node: ast.AST) -> set[str]:
    """Names a function reads that it does not make itself (its arguments and assignments)."""
    made = {a.arg for a in ast.walk(node) if isinstance(a, ast.arg)}
    made |= {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    read = {n.id for n in ast.walk(node) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return read - made


def _assignment(name: str, cribs) -> tuple[object, str] | None:
    """The module that assigns the constant name, and the assignment's source with its comment."""
    for module in _cribs_modules(cribs):
        source = inspect.getsource(module)
        lines = source.splitlines()
        for node in ast.parse(source).body:
            targets = [t for n in getattr(node, "targets", []) for t in ([n] + getattr(n, "elts", []))]
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in targets):
                first = node.lineno - 1
                while first > 0 and lines[first - 1].lstrip().startswith("#"):
                    first -= 1
                return module, "\n".join(lines[first:node.end_lineno])
    return None


def _cribs_modules(cribs) -> list:
    import importlib
    import pkgutil

    return [importlib.import_module(f"cribs.{m.name}") for m in pkgutil.iter_modules(cribs.__path__)]


def _data_lines(names: list[str], cribs) -> str:
    """The tables that come with the package: one import line and a comment, never the data."""
    sizes = []
    for name in names:
        value = getattr(cribs, name)
        sizes.append(f"{name} has {len(value):,} entries" if hasattr(value, "__len__") else f"{name} = {value:.2f}")
    return "\n".join([
        "# Tables that come with the package, counted from public-domain novels:",
        f"# {'; '.join(sizes)}.",
        f"from cribs import {', '.join(names)}",
    ])


def spelled_out(names: list[str], cribs) -> str:
    """The home block's code: the imports the names need, a blank line, then each one's source."""
    imports: dict[str, list[str]] = {}
    from_cribs: set[str] = set()
    parts, data = [], []
    for name in names:
        obj = getattr(cribs, name)
        if inspect.isfunction(obj):
            module, source = inspect.getmodule(obj), textwrap.dedent(inspect.getsource(obj)).rstrip()
        else:
            module, source = _assignment(name, cribs)
            if module.__name__ == DATA_MODULE:
                data.append(name)
                continue
        parts.append(source)
        known = _module_imports(module)
        for free in sorted(_free_names(ast.parse(source))):
            if free in names or free not in vars(module):
                continue  # defined in this same block, or a builtin
            if free in cribs.__all__:
                from_cribs.add(free)
            elif free in known:
                imports.setdefault(known[free], []).append(free)
            else:
                raise ValueError(f"{name} uses {free}, which is neither public in cribs nor imported")
    if data:
        parts.insert(0, _data_lines(data, cribs))
    head = [(s if s.startswith("import ") else f"{s} {', '.join(sorted(set(v)))}") for s, v in imports.items()]
    if from_cribs:
        head.append(f"from cribs import {', '.join(sorted(from_cribs))}")
    return ("\n".join(head) + "\n\n" if head else "") + "\n\n".join(parts)


# --- marker 2: the Tools from elsewhere box -------------------------------------------------


def _first_line(obj) -> str:
    doc = inspect.getdoc(obj) or ""
    return doc.strip().split("\n")[0]


def elsewhere_box(names: list[str], homes: dict[str, Chapter], by_id: dict[str, Chapter], cribs) -> str:
    """A green box: one line per borrowed name, linked to its home, then the primer."""
    lines = ["> **Tools from elsewhere**", ">"]
    for name in names:
        if name in STDLIB:
            how, what, home_id = STDLIB[name]
            home = by_id.get(home_id)
            link = f" [{home.label}]({APP_GUIDES}{home.id})" if home else ""
            lines.append(f"> - `{how}`: {what}.{link}")
        else:
            home = homes[name]
            what = _first_line(getattr(cribs, name)) or _constant_comment(name, cribs)
            lines.append(f"> - `{name}`: {what} [{home.label}]({APP_GUIDES}{home.id})")
    primer = by_id.get(PRIMER_ID)
    title = primer.label if primer else "Python for codebreakers"
    lines.append(f"> - Everything else comes from [{title}]({APP_GUIDES}{PRIMER_ID}), the primer.")
    return "\n".join(lines)


def _constant_comment(name: str, cribs) -> str:
    found = _assignment(name, cribs)
    comments = [line.lstrip("# ").strip() for line in found[1].splitlines() if line.lstrip().startswith("#")] if found else []
    return comments[0] if comments else ""


# --- marker 3: running the examples ---------------------------------------------------------


def run_example(code: str, namespace: dict) -> str:
    """Run one example block in the chapter's namespace and return what it printed."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, "<example>", "exec"), namespace)
    return out.getvalue()


# --- the whole book -------------------------------------------------------------------------


def _where(chapter: Chapter, i: int, root: Path | None) -> str:
    path = chapter.path
    try:
        path = path.relative_to(root) if root else path
    except ValueError:
        pass
    return f"{path}:{i + 1}"


def scan(chapters: list[Chapter], cribs, root: Path | None = None):
    """Find every marker and code block, check them, and return (homes, zones, problems)."""
    problems: list[str] = []
    homes: dict[str, Chapter] = {}
    home_at: dict[str, tuple[int, int, str]] = {}  # name -> (chapter rank, line, "file:line")
    zones: list[Zone] = []
    public = set(cribs.__all__)
    for rank, ch in enumerate(chapters):
        lines = ch.text.split("\n")
        blocks = blocks_of(lines)
        fenced = inside_blocks(blocks)
        ch_zones = [Zone(ch, a, b) for a, b in zones_of(ch, lines, fenced)]
        zone_at = {i: z for z in ch_zones for i in range(z.start, z.end)}
        for i, line in enumerate(lines):
            if i in fenced or not ANY_MARKER.search(line):
                continue
            where, zone = _where(ch, i, root), zone_at.get(i)
            home, other = HOME.match(line.strip()), ELSEWHERE.match(line.strip())
            if not (home or other):
                problems.append(f"{where}: a cribs marker must be alone on its line, as <!-- cribs: a, b --> or <!-- cribs-elsewhere: a, b -->: {line.strip()!r}")
                continue
            if zone is None:
                problems.append(f"{where}: a cribs marker outside the primer and the {SECTION} sections")
                continue
            names = names_in((home or other).group(1))
            if not names or not all(IDENTIFIER.match(n) for n in names):
                problems.append(f"{where}: the marker names no function, or a name that is not one: {line.strip()!r}")
                continue
            if other:
                if zone.elsewhere_line is not None:
                    problems.append(f"{where}: a second cribs-elsewhere marker in the same section")
                zone.elsewhere, zone.elsewhere_line = names, i
                continue
            fresh = []
            for name in names:
                if name not in public:
                    problems.append(f"{where}: cribs has no public name {name!r}")
                elif name in homes:
                    problems.append(f"{where}: {name} already has its home at {home_at[name][2]}")
                else:
                    homes[name], home_at[name] = ch, (rank, i, where)
                    fresh.append(name)
            try:
                code = spelled_out(fresh, cribs) if fresh else ""
            except Exception as e:  # a package problem, not the writer's: say so plainly
                problems.append(f"{where}: cannot spell out {', '.join(fresh)}: {e}")
                continue
            zone.code.append(code)
            for used in cribs_uses(code):
                zone.used.setdefault(used, i)
        for b in blocks:
            zone = zone_at.get(b.start)
            if zone is None:
                if CRIBS_CODE.search(b.code):
                    problems.append(f"{_where(ch, b.start, root)}: cribs code outside the primer and the {SECTION} sections")
                continue
            zone.code.append(b.code)
            for used in cribs_uses(b.code):
                zone.used.setdefault(used, b.start)
                if used not in public:
                    problems.append(f"{_where(ch, b.start, root)}: cribs has no public name {used!r}")
        zones += [(rank, z) for z in ch_zones]
    problems += _order_problems(zones, homes, home_at, root)
    for name in sorted(public - set(homes)):
        problems.append(f"cribs.{name} has no home: add <!-- cribs: {name} --> where the book first spells it out")
    return homes, [z for _, z in zones], problems


def _order_problems(zones, homes, home_at, root) -> list[str]:
    """Nothing used before its home, and each section's box lists exactly what it borrows."""
    problems = []
    for rank, z in zones:
        listed = set(z.elsewhere)
        for name, i in z.used.items():
            if name not in homes or name in listed:
                continue
            home, (home_rank, home_line, home_where) = homes[name], home_at[name]
            if (rank, i) < (home_rank, home_line):
                problems.append(f"{_where(z.chapter, i, root)}: {name} is used before its home ({home_where}); list it in this section's cribs-elsewhere marker")
            elif home.id != z.chapter.id and not home.primer:
                problems.append(f"{_where(z.chapter, i, root)}: {name} comes from {home.label}; list it in this section's cribs-elsewhere marker")
        code = "\n".join(z.code)
        for name in z.elsewhere:
            where = _where(z.chapter, z.elsewhere_line, root)
            if name in STDLIB:
                if not re.search(rf"\b{name}\b", code):
                    problems.append(f"{where}: {name} is listed in cribs-elsewhere but this section does not use it")
            elif name not in homes:
                problems.append(f"{where}: {name} is listed in cribs-elsewhere but is neither a cribs name with a home nor in the build's standard-library table (STDLIB)")
            elif name not in z.used:
                problems.append(f"{where}: {name} is listed in cribs-elsewhere but this section does not use it")
            elif homes[name].id == z.chapter.id:
                problems.append(f"{where}: {name} has its home in this chapter, so it is not from elsewhere")
    return problems


def expand_chapter(ch: Chapter, homes, by_id, cribs, problems: list[str], root: Path | None = None) -> str:
    """The chapter with its markers replaced and each example's output inserted after it."""
    lines = ch.text.split("\n")
    blocks = {b.start: b for b in blocks_of(lines)}
    random.seed(SEED)
    namespace: dict = {"__name__": f"book_{ch.id.replace('-', '_')}"}
    out, i = [], 0
    while i < len(lines):
        line, block = lines[i], blocks.get(i)
        if block:
            for k, n in _long_lines(block.code):
                problems.append(f"{_where(ch, block.start + 1 + k, root)}: a code line of {n} characters (at most {MAX_LINE}, so it can be copied from the PDF): break it inside brackets, or name a value first")
            out += lines[block.start:block.end + 1]
            if block.example:
                out += _example_output(ch, block, namespace, problems, root, lines)
            i = block.end + 1
            continue
        home, other = HOME.match(line.strip()), ELSEWHERE.match(line.strip())
        if home and all(n in homes and homes[n] is ch for n in names_in(home.group(1))):
            code = spelled_out(names_in(home.group(1)), cribs)
            for k, n in _long_lines(code):
                problems.append(f"{_where(ch, i, root)}: line {k + 1} of the spelled-out {home.group(1)} has {n} characters (at most {MAX_LINE}): shorten it in the cribs package")
            out += ["```python", code, "```"]
        elif other:
            known = [n for n in names_in(other.group(1)) if n in homes or n in STDLIB]
            out.append(elsewhere_box(known, homes, by_id, cribs))
        else:
            out.append(line)
        i += 1
    return "\n".join(out)


def _example_output(ch, block, namespace, problems, root, lines) -> list[str]:
    after = next((l for l in lines[block.end + 1:] if l.strip()), "")
    if FENCE.match(after) and FENCE.match(after).group(2) in ("text", OUTPUT):
        problems.append(f"{_where(ch, block.start, root)}: a text block right after an example: outputs are inserted by the build, so remove the typed one")
    try:
        printed = run_example(block.code, namespace)
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        line = next((f.lineno for f in reversed(tb) if f.filename == "<example>"), 0)
        problems.append(f"{_where(ch, block.start + line, root)}: the example block starting at line {block.start + 1} raised {type(e).__name__}: {e}")
        return []
    printed = printed.rstrip("\n")
    for k, n in _long_lines(printed):
        problems.append(f"{_where(ch, block.start, root)}: line {k + 1} of this example's output has {n} characters (at most {MAX_LINE}): print less per line, as a slice, with cribs.chunks, or one item per line")
    return ["", f"```{OUTPUT}", printed, "```"] if printed.strip() else []


def _long_lines(code: str) -> list[tuple[int, int]]:
    """Each line over MAX_LINE characters, as (its index in code, its length)."""
    return [(k, len(line)) for k, line in enumerate(code.split("\n")) if len(line) > MAX_LINE]


def expand_book(chapters: list[Chapter], cribs=None, *, root: Path | None = None) -> dict[str, str]:
    """Every chapter's text with its Python expanded, by chapter id; raises BookError on any problem."""
    if cribs is None:
        import cribs
    homes, zones, problems = scan(chapters, cribs, root)
    by_id = {ch.id: ch for ch in chapters}
    by_id.update({ch.id[:2]: ch for ch in chapters if ch.id[:2].isdigit() and ch.id[:2] != "00"})
    expanded = {ch.id: expand_chapter(ch, homes, by_id, cribs, problems, root) for ch in chapters}
    if problems:
        raise BookError(problems)
    return expanded


# --- notebooks ------------------------------------------------------------------------------


def _md_cell(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(keepends=True)}


def _code_cell(code: str) -> dict:
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": code.rstrip("\n").splitlines(keepends=True)}


def notebook(ch: Chapter, expanded: str) -> dict | None:
    """The chapter's Python (the whole primer, or a guide's With Python section) as a Colab notebook."""
    lines = expanded.split("\n")
    blocks = blocks_of(lines)
    ranges = zones_of(ch, lines, inside_blocks(blocks))
    if not ranges:
        return None
    start, end = ranges[0]
    title = ch.title if ch.primer else f"{ch.title}: {SECTION}"
    cells = [
        _md_cell(f"# {title}\n\nThe code of [{ch.label}]({APP_GUIDES}{ch.id}) in the book *Cryptanalysis guides for young codebreakers*. Run the first cell once: it installs the book's package, `cribs`."),
        _code_cell("%pip install cribs"),
    ]
    prose: list[str] = []
    by_start = {b.start: b for b in blocks}
    previous_example, i = False, start + (0 if ch.primer else 1)
    while i < end:
        b = by_start.get(i)
        if b and b.info == "python":
            cells += [_md_cell("\n".join(prose))] if "".join(prose).strip() else []
            prose, previous_example = [], b.example
            cells.append(_code_cell(b.code))
            i = b.end + 1
            continue
        if b and b.info == OUTPUT and previous_example:
            previous_example, i = False, b.end + 1  # the output: the notebook prints its own
            continue
        if lines[i].strip():
            previous_example = False
        prose.append(lines[i].replace("](figures/", f"]({FIGURES_RAW}"))
        i += 1
    cells += [_md_cell("\n".join(prose))] if "".join(prose).strip() else []
    meta = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}
    return {"cells": cells, "metadata": meta, "nbformat": 4, "nbformat_minor": 5}


def notebooks(chapters: list[Chapter], expanded: dict[str, str]) -> dict[str, str]:
    """Each notebook's file name and JSON text."""
    out = {}
    for ch in chapters:
        nb = notebook(ch, expanded[ch.id])
        if nb is not None:
            out[ch.notebook] = json.dumps(nb, indent=1, ensure_ascii=False) + "\n"
    return out


def missing_notebook_links(chapters: list[Chapter], files: dict[str, str]) -> list[str]:
    """Sections that do not link to their own Colab notebook yet (a warning, not a failure)."""
    return [f"{ch.path.name}: no link to {COLAB}{ch.notebook}" for ch in chapters if ch.notebook in files and f"{COLAB}{ch.notebook}" not in ch.text]


# --- a tiny book, to check this step on its own ---------------------------------------------

FIXTURE_PRIMER = """\
# Python for codebreakers

<!-- cribs: ALPHABET, to_number, to_letter -->

<!-- cribs: shift, caesar -->

```python
import cribs
print(cribs.caesar("HAL", 1))
```
"""

FIXTURE_GUIDE = """\
# Index of coincidence

## By hand or by computer

No Python here.

## With Python

<!-- cribs-elsewhere: ioc -->

<!-- cribs: vigenere -->

```python
import cribs
print(cribs.vigenere("ATTACK", "LEMON"), round(cribs.ioc("AABB"), 3))
```

## Try it yourself
"""


def self_check(cribs=None) -> list[str]:
    """Run the step on a tiny book (good and bad); return what went wrong, or nothing."""
    if cribs is None:
        import cribs

    names = ["ALPHABET", "to_number", "to_letter", "shift", "caesar", "vigenere", "ioc"]
    # A stand-in for the package with only what the fixture needs, so no other name lacks a home.
    tiny = SimpleNamespace(__all__=names, __path__=cribs.__path__, **{n: getattr(cribs, n) for n in names})
    found = []
    primer = Chapter(PRIMER_ID, Path("primer.md"), FIXTURE_PRIMER, "Python for codebreakers")
    other = Chapter("01-reading-the-clues", Path("01.md"), "# Clues\n\n## With Python\n\n<!-- cribs: ioc -->\n", "Reading the clues")
    guide = Chapter("04-index-of-coincidence", Path("04.md"), FIXTURE_GUIDE, "Index of coincidence")
    out = expand_book([primer, other, guide], tiny)
    expect = {
        PRIMER_ID: ['ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"', "def caesar(text, k):", "```output\nIBM\n```"],
        "04-index-of-coincidence": ["from itertools import cycle\nfrom cribs import shift, to_number\n\ndef vigenere", "> **Tools from elsewhere**", f"({APP_GUIDES}01-reading-the-clues)", "LXFOPV 0.333"],
    }
    for cid, pieces in expect.items():
        found += [f"fixture {cid}: expected {p!r}" for p in pieces if p not in out[cid]]
    if "from cribs import shift" in out[PRIMER_ID]:
        found.append("fixture: shift is imported in the block that defines it")
    bad_cases = {
        "a marker naming a missing function": (FIXTURE_GUIDE.replace("cribs: vigenere", "cribs: vigenere, nope"), "no public name 'nope'"),
        "an example that raises": (FIXTURE_GUIDE.replace('"LEMON"', "1"), "raised TypeError"),
        "a borrowed name not listed": (FIXTURE_GUIDE.replace("<!-- cribs-elsewhere: ioc -->", ""), "ioc comes from Guide 01"),
        "a listed name not used": (FIXTURE_GUIDE.replace("cribs-elsewhere: ioc", "cribs-elsewhere: ioc, gcd"), "gcd is listed"),
        "cribs code outside With Python": (FIXTURE_GUIDE.replace("No Python here.", "```python\nimport cribs\n```"), "outside the primer"),
        "a broken marker": (FIXTURE_GUIDE.replace("<!-- cribs: vigenere -->", "<!-- cribs vigenere -->"), "must be alone on its line"),
        "a code line too long to copy": (FIXTURE_GUIDE.replace('import cribs\nprint(', 'import cribs\n' + "x = 1  # " + "-" * MAX_LINE + "\nprint("), "a code line of"),
        "an output line too long to copy": (FIXTURE_GUIDE.replace('"ATTACK"', '"ATTACK" * 20'), "of this example's output"),
    }
    for what, (text, message) in bad_cases.items():
        try:
            expand_book([primer, other, Chapter(guide.id, guide.path, text, guide.title)], tiny)
            found.append(f"fixture: {what} was not caught")
        except BookError as e:
            if not any(message in p for p in e.problems):
                found.append(f"fixture: {what} gave {e.problems} instead of {message!r}")
    return found
