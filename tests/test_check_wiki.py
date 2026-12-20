"""Tests for skills/wiki/scripts/check_wiki.py. Run: python3 -m unittest discover tests"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta

WIKI = os.path.join(os.path.dirname(__file__), "..", "skills", "wiki")
SCRIPT = os.path.join(WIKI, "scripts", "check_wiki.py")


def current_format():
    with open(os.path.join(WIKI, "references", "format-changes.md"), encoding="utf-8") as f:
        text = f.read()
    return int(re.findall(r"^## Format (\d+)$", text, re.M)[-1])


BLOCK = """# Projeto

<!-- projectist:inicio -->
<!-- projectist:idioma pt-BR -->
{stamp}
Um projeto de teste.

## Núcleo (sempre vale)

{core}

## Índice

| Quando a conversa envolver... | Leia |
|---|---|
{rows}

## Mantendo o wiki

Ofereça salvar.
<!-- projectist:fim -->
"""


def build(root, core=3, rows=("a",), refs=None, inbox=(), stamp="current", core_link="_ref/a.md"):
    refs = refs if refs is not None else {"a": "# A\n\nSee also: [A](a.md)\n"}
    for d in ("_in", "_tmp", "_src", "_ref"):
        os.makedirs(os.path.join(root, d), exist_ok=True)
        open(os.path.join(root, d, ".gitkeep"), "w").close()
    if stamp == "current":
        stamp = current_format()
    text = BLOCK.format(
        stamp="" if stamp is None else f"<!-- projectist:format {stamp} -->",
        core="\n".join(f"- item {i}" + (f" ([A]({core_link}))" if core_link else "") for i in range(core)),
        rows="\n".join(f"| {r} | [{r}.md](_ref/{r}.md) |" for r in rows),
    )
    with open(os.path.join(root, "CLAUDE.md"), "w") as f:
        f.write(text)
    for name, body in refs.items():
        with open(os.path.join(root, "_ref", name + ".md"), "w") as f:
            f.write(body)
    for name in inbox:
        open(os.path.join(root, "_in", name), "w").close()
    open(os.path.join(root, "_ref", "_log.md"), "w").write("- 2026-11-28: wiki criado em [A](a.md).\n")


MAP = """# Projetos

<!-- projectist:map-start -->
## Projetos vizinhos

| Assunto | Pasta |
|---|---|
{rows}
<!-- projectist:map-end -->
"""


def write_map(root, folders):
    """Write the map of sibling projects in the parent folder's CLAUDE.md, one row per folder."""
    with open(os.path.join(os.path.dirname(root), "CLAUDE.md"), "w") as f:
        f.write(MAP.format(rows="\n".join(f"| assunto de {name} | `{name}/` |" for name in folders)))


def run(root, *files):
    p = subprocess.run([sys.executable, SCRIPT, root, *files], capture_output=True, text=True)
    return p.returncode, p.stdout


class CheckWiki(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = os.path.join(self.tmp.name, "projeto")
        os.makedirs(self.root)
        write_map(self.root, ["projeto"])

    def tearDown(self):
        self.tmp.cleanup()

    def test_correct_wiki(self):
        build(self.root, inbox=(".DS_Store",))
        self.assertEqual(run(self.root), (0, "wiki ok\n"))

    def test_each_problem(self):
        build(
            self.root,
            core=11,
            rows=("a", "missing"),
            refs={
                "a": "# A\n\nSee also: [B](gone.md)\n",
                "orphan": "# O\n",
                "long": "x\n" * 121,
            },
            inbox=("exame.pdf",),
        )
        code, out = run(self.root)
        self.assertEqual(code, 1)
        for expected in (
            "core has 11 items, over 10",
            "index points to _ref/missing.md, which doesn't exist",
            "_ref/orphan.md: not in the index",
            "_ref/long.md: not in the index",
            "_ref/long.md: 121 lines, over 120",
            "_ref/a.md: broken link to gone.md",
            "_in/exame.pdf: not digested",
        ):
            self.assertIn(expected, out)

    def test_only_named_files_get_size_and_links(self):
        build(self.root, rows=("a", "long"), refs={"a": "[x](gone.md)\n", "long": "x\n" * 121})
        code, out = run(self.root, "_ref/a.md")
        self.assertIn("_ref/a.md: broken link to gone.md", out)
        self.assertNotIn("121 lines", out)

    def test_default_folders(self):
        build(self.root)
        os.remove(os.path.join(self.root, "_src", ".gitkeep"))
        shutil.rmtree(os.path.join(self.root, "_in"))
        shutil.rmtree(os.path.join(self.root, "_tmp"))
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("_in/: missing", out)
        self.assertIn("_tmp/: missing", out)
        self.assertIn("_src/.gitkeep: missing", out)
        self.assertNotIn("_ref/", out)

    def test_tmp_gitkeep_and_contents(self):
        build(self.root)
        os.remove(os.path.join(self.root, "_tmp", ".gitkeep"))
        open(os.path.join(self.root, "_tmp", "2026-11-29_research-x.md"), "w").close()
        os.makedirs(os.path.join(self.root, "_tmp", "2026-11-29_prototipo"))
        self.assertEqual(run(self.root), (1, "_tmp/.gitkeep: missing\n"))

    def test_log_in_ref(self):
        build(self.root, refs={"a": "x\n" * 121})
        with open(os.path.join(self.root, "_ref", "_log.md"), "a") as f:
            f.write("x\n" * 130 + "- [B](gone.md)\n")
        code, out = run(self.root)
        self.assertNotIn("_ref/_log.md: not in the index", out)
        self.assertNotIn("_ref/_log.md: 1", out)
        self.assertIn("_ref/_log.md: broken link to gone.md", out)
        self.assertNotIn("broken link to a.md", out)

    def test_log_at_root(self):
        build(self.root)
        os.remove(os.path.join(self.root, "_ref", "_log.md"))
        open(os.path.join(self.root, "_log.md"), "w").write("- [A](_ref/a.md), [B](_ref/gone.md)\n")
        code, out = run(self.root)
        self.assertEqual(code, 1)
        self.assertIn("_log.md: broken link to _ref/gone.md", out)
        self.assertNotIn("broken link to _ref/a.md", out)

    def test_sources_exist(self):
        build(self.root, refs={
            "a": "---\nupdated: 2026-11-27\nsources: [_src/x.md, _src/gone.pdf]\n---\n# A\n",
            "b": "---\nsources:\n  - _src/x.md\n  - _src/lost.md\n---\n# B\n",
        }, rows=("a", "b"))
        open(os.path.join(self.root, "_src", "x.md"), "w").close()
        self.assertEqual(run(self.root), (1, "_ref/a.md: source _src/gone.pdf doesn't exist\n_ref/b.md: source _src/lost.md doesn't exist\n"))
        self.assertEqual(run(self.root, "_ref/b.md"), (1, "_ref/b.md: source _src/lost.md doesn't exist\n"))

    def test_see_also_links_back(self):
        refs = {"a": "# A\n\nSee also: [B](b.md), [C](c.md)\n", "b": "# B\n", "c": "# C\n\nSee also: [A](a.md)\n", "d": "# D\n"}
        build(self.root, refs=refs, rows=("a", "b", "c", "d"))
        self.assertEqual(run(self.root), (1, '_ref/a.md: "See also" links to b.md, which doesn\'t link back\n'))
        self.assertEqual(run(self.root, "_ref/b.md")[1], '_ref/a.md: "See also" links to b.md, which doesn\'t link back\n')
        self.assertEqual(run(self.root, "_ref/d.md"), (0, "wiki ok\n"))

    def test_uncited_originals(self):
        build(self.root, refs={"a": "---\nsources: [_src/cited.pdf]\n---\n# A\n"})
        for name in ("cited.pdf", "2026-11-20_old.pdf", ".DS_Store"):
            open(os.path.join(self.root, "_src", name), "w").close()
        expected = (1, "_src/2026-11-20_old.pdf: no reference cites it in sources\n")
        self.assertEqual(run(self.root), expected)
        self.assertEqual(run(self.root, "_ref/a.md"), expected)

    def test_expired_note_in_log(self):
        build(self.root, refs={"a": "---\nsources: [_src/cited.pdf]\n---\n# A\n"})
        for name in ("cited.pdf", "trip.md", "other.md"):
            open(os.path.join(self.root, "_src", name), "w").close()
        with open(os.path.join(self.root, "_ref", "_log.md"), "a") as f:
            f.write("- 2026-12-09: viagem salva em [Viagem](trip.md).\n"
                    "- 2027-01-08: [Viagem](trip.md) (expired) excluída, nota [trip.md](../_src/trip.md) (expired).\n"
                    "- 2027-01-09: outra digerida, [other.md](../_src/other.md), em [Gone](gone.md).\n")
        self.assertEqual(run(self.root), (1, "_ref/_log.md: broken link to gone.md\n_src/other.md: no reference cites it in sources\n"))

    def test_expired_note_in_root_log(self):
        build(self.root, refs={"a": "---\nsources: [_src/cited.pdf]\n---\n# A\n"}, stamp=1)
        for name in ("cited.pdf", "trip.md"):
            open(os.path.join(self.root, "_src", name), "w").close()
        os.remove(os.path.join(self.root, "_ref", "_log.md"))
        open(os.path.join(self.root, "_log.md"), "w").write("- 2027-01-08: Viagem excluída, nota [trip.md](_src/trip.md) (expired).\n")
        self.assertNotIn("_src/trip.md", run(self.root)[1])

    def test_format_stamp(self):
        current = current_format()
        build(self.root, stamp=None)
        self.assertEqual(run(self.root), (1, f"CLAUDE.md: format 0 (no stamp), behind the current format {current}\n"))
        build(self.root, stamp=current - 1)
        self.assertEqual(run(self.root, "_ref/a.md"), (1, f"CLAUDE.md: format {current - 1}, behind the current format {current}\n"))
        build(self.root, stamp=current + 1)
        self.assertEqual(run(self.root), (1, f"CLAUDE.md: format {current + 1}, newer than this plugin's {current}\n"))

    def test_core_links(self):
        build(self.root, core=1, core_link=None)
        self.assertEqual(run(self.root), (1, "CLAUDE.md: core item with no link to _ref/: - item 0\n"))
        build(self.root, core=1, core_link="_src/x.md")
        self.assertEqual(run(self.root), (1, "CLAUDE.md: core item with no link to _ref/: - item 0 ([A](_src/x.md))\nCLAUDE.md: broken link to _src/x.md\n"))
        build(self.root, core=1, core_link="_ref/gone.md")
        self.assertEqual(run(self.root), (1, "CLAUDE.md: broken link to _ref/gone.md\n"))
        build(self.root, core=1, core_link=None, stamp=2)
        self.assertNotIn("core item", run(self.root)[1])

    def test_expired_lines(self):
        today = date.today()
        yesterday = today - timedelta(days=1)
        build(self.root, core=2, refs={"a": f"# A\n\n- Viagem. (until {yesterday})\n- Obra. (until {today})\n- Mudança (until 2027-02-30)\n\nSee also: [A](a.md)\n"})
        claude = os.path.join(self.root, "CLAUDE.md")
        text = open(claude, encoding="utf-8").read().replace("- item 1 ([A](_ref/a.md))", f"- item 1 ([A](_ref/a.md)) (until {yesterday})")
        open(claude, "w", encoding="utf-8").write(text)
        self.assertEqual(run(self.root), (1,
            f"CLAUDE.md:11: expired core item: - item 1 ([A](_ref/a.md)) (until {yesterday})\n"
            f"_ref/a.md:3: expired: - Viagem. (until {yesterday})\n"))
        self.assertNotIn("_ref/a.md:", run(self.root, "_ref/b.md")[1])

    def test_templates_carry_current_format(self):
        for name in ("block.md", "block.pt-BR.md"):
            with open(os.path.join(WIKI, "assets", name), encoding="utf-8") as f:
                text = f.read()
            self.assertIn(f"<!-- projectist:idioma LANGUAGE -->\n<!-- projectist:format {current_format()} -->\n", text)

    def test_no_block(self):
        open(os.path.join(self.root, "CLAUDE.md"), "w").write("# só texto\n")
        self.assertEqual(run(self.root), (1, "CLAUDE.md: no projectist block\n"))


    def test_map(self):
        build(self.root)
        os.remove(os.path.join(self.tmp.name, "CLAUDE.md"))
        self.assertEqual(run(self.root), (1, "../CLAUDE.md: no map of sibling projects\n../CLAUDE.md: map has no row for projeto/\n"))
        path = os.path.join(self.root, "CLAUDE.md")
        text = open(path).read().replace("<!-- projectist:inicio -->", "<!-- projectist:inicio -->\n<!-- projectist:consult closed -->")
        open(path, "w").write(text)
        self.assertEqual(run(self.root), (0, "wiki ok\n"))
        build(self.root)
        for name, closed in (("saude", False), ("receitas", True)):
            build(os.path.join(self.tmp.name, name))
            if closed:
                path = os.path.join(self.tmp.name, name, "CLAUDE.md")
                text = open(path).read().replace("<!-- projectist:inicio -->", "<!-- projectist:inicio -->\n<!-- projectist:consult closed -->")
                open(path, "w").write(text)
        os.makedirs(os.path.join(self.tmp.name, "codigo"))
        write_map(self.root, ["projeto", "codigo", "receitas", "sumiu"])
        self.assertEqual(run(self.root), (1, (
            "../CLAUDE.md: map row points to codigo/, which has no wiki\n"
            "../CLAUDE.md: map row points to receitas/, whose wiki is closed\n"
            "../CLAUDE.md: map row points to sumiu/, which has no wiki\n"
            "../CLAUDE.md: map has no row for saude/\n"
        )))
        self.assertEqual(run(self.root, "_ref/a.md"), (0, "wiki ok\n"))

    def test_map_is_not_a_wiki(self):
        build(self.root)
        self.assertEqual(run(self.tmp.name), (1, "CLAUDE.md: no projectist block\n"))


if __name__ == "__main__":
    unittest.main()
