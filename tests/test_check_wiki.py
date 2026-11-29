"""Tests for skills/wiki/scripts/check_wiki.py. Run: python3 -m unittest discover tests"""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "..", "skills", "wiki", "scripts", "check_wiki.py")

BLOCK = """# Projeto

<!-- projectist:inicio -->
<!-- projectist:idioma pt-BR -->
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


def build(root, core=3, rows=("a",), refs=None, inbox=()):
    refs = refs if refs is not None else {"a": "# A\n\nSee also: [A](a.md)\n"}
    for d in ("_in", "_tmp", "_src", "_ref"):
        os.makedirs(os.path.join(root, d), exist_ok=True)
        open(os.path.join(root, d, ".gitkeep"), "w").close()
    text = BLOCK.format(
        core="\n".join(f"- item {i}" for i in range(core)),
        rows="\n".join(f"| {r} | [{r}.md](_ref/{r}.md) |" for r in rows),
    )
    with open(os.path.join(root, "CLAUDE.md"), "w") as f:
        f.write(text)
    for name, body in refs.items():
        with open(os.path.join(root, "_ref", name + ".md"), "w") as f:
            f.write(body)
    for name in inbox:
        open(os.path.join(root, "_in", name), "w").close()
    open(os.path.join(root, "_log.md"), "w").write("- 2026-11-28: wiki criado.\n")


def run(root, *files):
    p = subprocess.run([sys.executable, SCRIPT, root, *files], capture_output=True, text=True)
    return p.returncode, p.stdout


class CheckWiki(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = self.tmp.name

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

    def test_no_block(self):
        open(os.path.join(self.root, "CLAUDE.md"), "w").write("# só texto\n")
        self.assertEqual(run(self.root), (1, "CLAUDE.md: no projectist block\n"))


if __name__ == "__main__":
    unittest.main()
