"""release.py's leftover-Japanese scan skips the staff credits' pointer table and nothing beside it.

The table (102 pointers) sits right behind the credits strings and its bytes read as kana. Real text planted against
either edge must still be reported, and a table entry that is no ROM pointer must stop the release.
"""
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import release  # noqa: E402
import version  # noqa: E402

TOOL = release.SKILL / "scripts/jp_left.py"
KANA = bytes.fromhex("10024E0827340C36")  # タイプクラッシュ, the skill 46667C as the Japanese ROM stores it (jp.tbl)
GAMES = [pytest.param(n, marks=pytest.mark.skipif(not (v.rom.is_file() and TOOL.is_file()), reason=f"no {n} dump/tool"))
         for n, v in sorted(version.VERSIONS.items())]


@pytest.fixture
def scan(request, tmp_path, monkeypatch):
    before = version.current()
    version.select(request.param)
    monkeypatch.setattr(release, "TMP", tmp_path)
    lo = version.at(release.CREDITS_PTRS[0])
    hi = lo + release.CREDITS_PTRS[1] - release.CREDITS_PTRS[0]

    def go(plant):
        rom = bytearray(version.current().rom.read_bytes())
        for at, data in plant.items():
            rom[at:at + len(data)] = data
        built, strings = tmp_path / "t.gba", tmp_path / "t.strings.tsv"
        built.write_bytes(rom)
        # the only strings of this build: one ending at the table, one starting right behind it
        strings.write_text(f"a\t{0x8000000 + lo - 8:X}\nb\t{0x8000000 + hi:X}\n", encoding="utf-8")
        r = subprocess.run([str(c) for c in release.jp_left_cmd(built, strings)], capture_output=True, text=True,
                           encoding="utf-8")
        return r.returncode, [int(l.split()[0], 16) for l in r.stdout.splitlines() if l.startswith("0x")]

    yield go, lo, hi
    version.select(next(n for n, v in version.VERSIONS.items() if v is before))


@pytest.mark.parametrize("scan", GAMES, indirect=True)
def test_text_against_either_edge_is_reported(scan):
    go, lo, hi = scan
    edges = {lo - len(KANA), hi}
    rc, found = go(dict.fromkeys(edges, KANA))
    assert rc == 1 and edges <= set(found), f"reported {[hex(at) for at in found]}, planted {[hex(at) for at in edges]}"
    assert not [at for at in found if lo <= at < hi]  # nothing inside the table


@pytest.mark.parametrize("scan", GAMES, indirect=True)
def test_entry_that_is_no_pointer_stops(scan):
    go, lo, hi = scan
    assert (hi - lo) // 4 == 102
    for at in (lo, lo + 200, hi - 4):
        with pytest.raises(SystemExit, match="is no ROM pointer"):
            go({at: b"\xFF" * 4})
