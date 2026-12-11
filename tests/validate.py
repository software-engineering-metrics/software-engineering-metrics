#!/usr/bin/env python3
"""
Comprehensive validation suite for the Software Engineering Metrics book.

Run:  python3 tests/validate.py   (from the repository root, or anywhere)

Exit code 0 if every check passes, 1 otherwise. Designed for CI and pre-commit use.
The checks below are the executable form of the conventions in spec/conventions.md.
The book is published in four locales (spec/locales.md); most checks run once
per locale, and a few (spec title matching, README/site nav) run only against
the reference locale, en-gb-oxendict, since only its titles are hand-authored
English text that spec/structure.md asserts verbatim.
"""
import os, re, sys, glob

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
from section_names import section_dir

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCALES = ["en-gb-oxendict", "en-001", "en-gb", "en-us"]
REFERENCE_LOCALE = "en-gb-oxendict"

REQUIRED_SECTIONS = [
    "## Overview and motivation", "## Key principles", "## Recommendations",
    "## Trade-offs: pros and cons", "## Questions to discuss with your team",
    "## Sector lens", "## Examples", "## Business case",
    "## Anti-patterns", "## Maturity model", "## Ideas for discussion",
    "## Key takeaways", "## References and further reading",
]
FORBIDDEN = [r"\bnot only\b", r"\bbut also\b", r"\bload.bearing\b"]

# Minimum word count for substantive chapters (parts 1-8, chapter >= 1).
# Chapters listed in the allowlist are intentionally below the floor; shrink
# the list as thin chapters are brought up to depth.
WORD_FLOOR = 1500
WORD_FLOOR_ALLOWLIST: set[str] = set()

# The prose cross-reference pattern, mirroring the sibling
# software-engineering-guide project's guide_xref matcher.
_REF = r"\d{1,2}\.\d{1,2}"
_DESC = r"(?:\s*\([^()]*\))?"
_CONN = r"(?:[,;]?\s+(?:and\s+|or\s+|to\s+|through\s+)?|[,;]\s*|\s*[–-]\s*)"
XREF_CHAIN = re.compile(rf"(?i)\btopics?[,:]?\s+(?:{_REF}{_DESC}{_CONN}?)+")

# These files document the style rules, so they are allowed to quote the very
# tokens the rules forbid (the em-dash character and the banned phrases). Every
# other file, including all chapters and examples, must stay clean.
STYLE_EXEMPT = {"AGENTS.md", "AGENTS/style.md", "spec/conventions.md", "spec/index.md", "spec/README.md"}
for _loc in LOCALES:
    STYLE_EXEMPT.add(f"locales/{_loc}/contributing/testing.md")
    STYLE_EXEMPT.add(f"locales/{_loc}/contributing/style-rules.md")
    STYLE_EXEMPT.add(f"locales/{_loc}/contributing/index.md")

def _peer_id_files(directory):
    out = {}
    for _sc in glob.glob(os.path.join(directory, "*.locale-peer-id")):
        out[open(_sc, encoding="utf-8").read().strip()] = _sc[: -len(".locale-peer-id")] + ".md"
    return out

# Hand-translated locales keep translated file and directory names, so their
# copies of those three files are found through the shared .locale-peer-id.
_ref_contrib = _peer_id_files(os.path.join(ROOT, "locales", REFERENCE_LOCALE, "contributing"))
_exempt_ids = {i for i, f in _ref_contrib.items()
               if os.path.basename(f) in ("testing.md", "style-rules.md", "index.md")}
for _loc_dir in glob.glob(os.path.join(ROOT, "locales", "*")):
    _loc = os.path.basename(_loc_dir)
    for _id, _f in _peer_id_files(os.path.join(_loc_dir, section_dir(_loc, "contributing"))).items():
        if _id in _exempt_ids:
            STYLE_EXEMPT.add(os.path.relpath(_f, ROOT))

failures = []
def check(name, ok, detail=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f"  {detail}" if detail and not ok else ""))
    if not ok:
        failures.append(name + (f": {detail}" if detail else ""))

def read(p): return open(p, encoding="utf-8").read()
def dec(f):
    m = re.match(r"(\d+)-(\d+)-", os.path.basename(f))
    return (int(m.group(1)), int(m.group(2)))

# Walk the repository for Markdown files, skipping build output, virtual
# environments, the site (its own project, governed by its own AGENTS.md, not
# these content rules), and other hidden or vendored directories.
SKIP_DIRS = {"software-engineering-metrics.github.io", "node_modules", "__pycache__"}
all_md = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if not d.startswith(".") and d not in SKIP_DIRS]
    all_md += [os.path.join(dirpath, fn) for fn in filenames if fn.endswith(".md")]

chapters_by_locale = {}
disk_by_locale = {}
for loc in LOCALES:
    ch_dir = os.path.join(ROOT, "locales", loc, section_dir(loc, "chapters"))
    chs = sorted(glob.glob(os.path.join(ch_dir, "*.md")), key=dec)
    chapters_by_locale[loc] = chs
    disk_by_locale[loc] = set(f"{dec(f)[0]}.{dec(f)[1]}" for f in chs)

disk = disk_by_locale[REFERENCE_LOCALE]

# 0. Every locale has the identical set of chapter numbers.
mismatched = {loc: sorted(disk_by_locale[loc] ^ disk) for loc in LOCALES if disk_by_locale[loc] != disk}
check("every locale has the same topic set", not mismatched, f"{mismatched}")

for loc in LOCALES:
    chapters = chapters_by_locale[loc]

    # 1. Exactly 63 chapters.
    check(f"[{loc}] exactly 63 topics", len(chapters) == 63, f"found {len(chapters)}")

    # 2. Per-part numbering is contiguous starting at N.0.
    byp = {}
    for f in chapters:
        p, c = dec(f); byp.setdefault(p, []).append(c)
    bad = [p for p in byp if sorted(byp[p]) != list(range(len(byp[p])))]
    check(f"[{loc}] per-part numbering contiguous from N.0", not bad, f"parts with gaps: {bad}")

    # 3. H1 heading matches the filename decimal.
    mm = []
    for f in chapters:
        d = f"{dec(f)[0]}.{dec(f)[1]}"
        h1 = next((ln[2:].strip() for ln in read(f).splitlines() if ln.startswith("# ")), "")
        if not h1.startswith(d): mm.append(os.path.basename(f))
    check(f"[{loc}] H1 matches filename decimal", not mm, f"{mm}")

    # 4. Substantive chapters (parts 1-8, chapter >= 1) have all required sections.
    missing = {}
    for f in chapters:
        p, c = dec(f)
        if p <= 8 and c >= 1:
            t = read(f)
            miss = [s for s in REQUIRED_SECTIONS if s not in t]
            if miss: missing[os.path.basename(f)] = miss
    check(f"[{loc}] substantive topics have all required sections", not missing, f"{missing}")

    # 4b. The required sections appear in exactly the template order (the sequence
    # of recognized ## headings, not just membership). Extra unrecognized headings
    # are allowed anywhere.
    disorder = {}
    for f in chapters:
        p, c = dec(f)
        if p <= 8 and c >= 1:
            seq = []
            for ln in read(f).splitlines():
                if ln.startswith("## "):
                    for s in REQUIRED_SECTIONS:
                        if ln.startswith(s):
                            seq.append(s)
                            break
            if seq != REQUIRED_SECTIONS:
                disorder[os.path.basename(f)] = seq
    check(f"[{loc}] required sections in exact template order", not disorder,
          f"{dict(list(disorder.items())[:2])}")

    # 4c. Substantive chapters meet the minimum word count, unless allowlisted.
    thin = {}
    for f in chapters:
        p, c = dec(f)
        if p <= 8 and c >= 1 and f"{p}.{c}" not in WORD_FLOOR_ALLOWLIST:
            words = len(read(f).split())
            if words < WORD_FLOOR:
                thin[f"{p}.{c}"] = words
    check(f"[{loc}] substantive topics have at least {WORD_FLOOR} words", not thin,
          f"offending counts: {dict(sorted(thin.items(), key=lambda kv: kv[1]))}")

    # 8. Wikipedia links are well-formed.
    badwiki = []
    for f in chapters:
        for m in re.finditer(r"\]\((https?://[^)]*wikipedia[^)]*)\)", read(f)):
            if not m.group(1).startswith("https://en.wikipedia.org/wiki/"):
                badwiki.append(f"{os.path.basename(f)}: {m.group(1)}")
    check(f"[{loc}] wikipedia links well-formed", not badwiki, f"{badwiki[:8]}")

# 5. No em-dash anywhere in prose files (style-documentation files exempt).
em = {os.path.relpath(f, ROOT): read(f).count("—") for f in all_md
      if os.path.relpath(f, ROOT) not in STYLE_EXEMPT and read(f).count("—")}
check("no em-dashes (U+2014)", not em, f"{em}")

# 5b. En-dashes (U+2013) appear only between digits, i.e. in numeric ranges
# such as 1–9 or 2.1–2.8 (style-documentation files exempt).
endash = []
for f in all_md:
    rel = os.path.relpath(f, ROOT)
    if rel in STYLE_EXEMPT:
        continue
    t = read(f)
    for m in re.finditer("–", t):
        prev = t[m.start() - 1] if m.start() else ""
        nxt = t[m.end()] if m.end() < len(t) else ""
        if not (prev.isdigit() and nxt.isdigit()):
            endash.append(f"{rel}:{t.count(chr(10), 0, m.start()) + 1}")
check("en-dashes (U+2013) only between digits", not endash, f"{endash[:8]}")

# 6. No forbidden LLM phrases (style-documentation files exempt).
ph = {}
for f in all_md:
    if os.path.relpath(f, ROOT) in STYLE_EXEMPT: continue
    hits = sum(len(re.findall(pat, read(f), re.I)) for pat in FORBIDDEN)
    if hits: ph[os.path.relpath(f, ROOT)] = hits
check("no forbidden phrases (not only / but also / load-bearing)", not ph, f"{ph}")

# 7. All internal .md links resolve.
broken = []
for f in all_md:
    base = os.path.dirname(f)
    for m in re.finditer(r"\]\((?!https?://|#|mailto:)([^)]+\.md)(?:#[^)]*)?\)", read(f)):
        if not os.path.exists(os.path.normpath(os.path.join(base, m.group(1)))):
            broken.append(f"{os.path.relpath(f, ROOT)} -> {m.group(1)}")
check("all internal .md links resolve", not broken, f"{broken[:8]}")

# 7b. Prose cross-references ("topic 2.1", "topics 2.1-2.8") in the site
# sources point at topics that exist on disk, so the site's auto-linking
# never leaves a reference unlinked and readers never chase a topic that is
# not there.
dangling = []
for f in all_md:
    rel = os.path.relpath(f, ROOT)
    if not rel.startswith("locales" + os.sep):
        continue
    t = read(f)
    for cm in XREF_CHAIN.finditer(t):
        for num in re.findall(_REF, cm.group(0)):
            if num not in disk:
                dangling.append(f"{rel}: topic {num}")
check("prose cross-references point at existing chapters", not dangling,
      f"{dangling[:8]}")

# 9. spec/structure.md lists exactly the chapters on disk (reference locale).
sp = os.path.join(ROOT, "spec", "structure.md")
if os.path.exists(sp):
    spec_ch = set(re.findall(r"^\| (\d+\.\d+) \|", read(sp), re.M))
    check("spec/structure.md matches disk (missing)", not (disk - spec_ch), f"{sorted(disk - spec_ch)[:8]}")
    check("spec/structure.md matches disk (extra)", not (spec_ch - disk), f"{sorted(spec_ch - disk)[:8]}")
    # 9b. Chapter H1 titles in the reference locale match the titles declared
    # in the spec manifest, character for character (not just the leading
    # decimal). Other locales' titles are translated and are not checked
    # against this English text; check 3 above already verifies their H1
    # decimal prefix.
    spec_titles = dict(re.findall(r"^\| (\d+\.\d+) \| (.+?) \| \[", read(sp), re.M))
    tmm = []
    for f in chapters_by_locale[REFERENCE_LOCALE]:
        d = f"{dec(f)[0]}.{dec(f)[1]}"
        h1 = next((ln[2:].strip() for ln in read(f).splitlines() if ln.startswith("# ")), "")
        want = f"{d} {spec_titles.get(d, '')}"
        if h1 != want:
            tmm.append(f"{os.path.basename(f)}: {h1!r} != {want!r}")
    check(f"[{REFERENCE_LOCALE}] topic H1 titles match spec/structure.md", not tmm, f"{tmm[:4]}")
else:
    check("spec/structure.md exists", False, "file missing")

# 9c. Every content file has a .locale-peer-id sidecar in every locale
# (see tools/gen_locale_peer_ids.py and
# spec/locales-for-global-sharing-with-svelte/index.md): a stable id a future
# translated locale (whose slugs will differ from the English source) uses to
# resolve "this page, in locale X" instead of matching on slug. Well-formed
# means exactly 32 lowercase hex characters plus a trailing newline, and the
# id for a given content file is byte-identical across all four locales,
# since today's four locales are mechanically derived spelling variants that
# share filenames exactly.
PEER_ID_SECTIONS = ["chapters", "front-matter", "examples", "contributing", "project"]
PEER_ID_RE = re.compile(r"^[0-9a-f]{32}\n$")
missing_peer_ids, malformed_peer_ids, mismatched_peer_ids = [], [], []
for section in PEER_ID_SECTIONS:
    ref_dir = os.path.join(ROOT, "locales", REFERENCE_LOCALE, section_dir(REFERENCE_LOCALE, section))
    if not os.path.isdir(ref_dir):
        continue
    for basename in sorted(os.listdir(ref_dir)):
        if not basename.endswith(".md"):
            continue
        sidecar_name = basename[: -len(".md")] + ".locale-peer-id"
        ids = {}
        for loc in LOCALES:
            path = os.path.join(ROOT, "locales", loc, section_dir(loc, section), sidecar_name)
            rel = os.path.relpath(path, ROOT)
            if not os.path.exists(path):
                missing_peer_ids.append(rel)
                continue
            content = read(path)
            if not PEER_ID_RE.match(content):
                malformed_peer_ids.append(rel)
                continue
            ids[loc] = content
        if len(set(ids.values())) > 1:
            mismatched_peer_ids.append(f"{section}/{sidecar_name}: {ids}")
check("every content file has a .locale-peer-id sidecar in every locale",
      not missing_peer_ids, f"{missing_peer_ids[:8]}")
check(".locale-peer-id sidecars are 32 lowercase hex chars plus newline",
      not malformed_peer_ids, f"{malformed_peer_ids[:8]}")
check(".locale-peer-id is identical across locales for the same content file",
      not mismatched_peer_ids, f"{mismatched_peer_ids[:4]}")

# 10. README and the reference locale's site home page and contents page
# link every chapter file.
for navrel in ["README.md",
               f"locales/{REFERENCE_LOCALE}/index.md",
               f"locales/{REFERENCE_LOCALE}/front-matter/table-of-contents.md"]:
    nav = read(os.path.join(ROOT, navrel))
    linked = set(f"{int(a)}.{int(b)}" for a, b in re.findall(r"topics/(\d+)-(\d+)-", nav))
    check(f"{navrel} links every chapter", not (disk - linked), f"missing {sorted(disk - linked)[:8]}")

# 11. llms.txt and llms.json (the AI agent index served by the site) are
# current: regenerating them into a temp directory reproduces the committed
# files byte for byte.
import subprocess, tempfile
with tempfile.TemporaryDirectory() as _tmp:
    _env = dict(os.environ, LLMS_OUT=_tmp)
    _run = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "gen_llms.py")],
                          env=_env, capture_output=True, text=True)
    _stale = []
    for _name in ("llms.txt", "llms.json"):
        _committed = os.path.join(ROOT, "software-engineering-metrics.github.io", "static", _name)
        _fresh = os.path.join(_tmp, _name)
        if _run.returncode != 0 or not os.path.exists(_committed) or not os.path.exists(_fresh) \
                or read(_committed) != read(_fresh):
            _stale.append(_name)
    check("llms.txt and llms.json are up to date (run `just llms`)", not _stale, f"{_stale} {_run.stderr[-200:]}")

# 12. The skills folder is the canonical copy of the agent skills; the copy
# Claude Code loads from .claude/skills must be identical to it.
_skill_diffs = []
for _skill in sorted(os.listdir(os.path.join(ROOT, "skills"))):
    _a = os.path.join(ROOT, "skills", _skill, "SKILL.md")
    _b = os.path.join(ROOT, ".claude", "skills", _skill, "SKILL.md")
    if not os.path.exists(_b) or read(_a) != read(_b):
        _skill_diffs.append(_skill)
check("skills/ and .claude/skills/ are identical (copy skills/ over .claude/skills/)",
      not _skill_diffs, f"{_skill_diffs}")

# 13. Every directory under locales/ is named "<language>-<region>" (for
# example "en-001", "cy-gb"; "en-gb-oxendict" adds a variant). Bare
# two-letter names ("en") are never directories, and never site routes.
_bad_locale_dirs = [d for d in sorted(os.listdir(os.path.join(ROOT, "locales")))
                    if os.path.isdir(os.path.join(ROOT, "locales", d))
                    and not re.fullmatch(r"[a-z]{2,3}-[a-z0-9]{2,3}(-[a-z]+)?", d)]
check('locales/ directories are named "<language>-<region>"', not _bad_locale_dirs, f"{_bad_locale_dirs}")

print()
if failures:
    print(f"RESULT: {len(failures)} check(s) FAILED")
    sys.exit(1)
print("RESULT: all checks passed")
sys.exit(0)
