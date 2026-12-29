"""Every name the game copies into a fixed buffer must keep its FE terminator (issue #3).

The copies (0x08040A4C / 0x08043294) take a byte count and never add a terminator. The sprite-text routine 0x08042218
then writes one 0x40-byte object per character until it reads FE: a cut name ran on for ~200 objects, over the battle
sprites and the field state. The count is read from each version's code here, so it can't drift from the ROM.
"""
import struct
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import lint  # noqa: E402
import rombuild  # noqa: E402
import texttables  # noqa: E402
import version  # noqa: E402

COPIES = (0x040A4C, 0x043294)  # Kuwagata offsets, like every address below
KINDS, SKILLS = 0x46A508, 0x466688  # weapon kinds, medal skills
GAMES = [pytest.param(n, marks=pytest.mark.skipif(not v.rom.is_file(), reason=f"no {n} dump"))
         for n, v in sorted(version.VERSIONS.items())]


def u16(rom, at):
    return struct.unpack_from("<H", rom, at)[0]


def u32(rom, at):
    return struct.unpack_from("<I", rom, at)[0]


def copy_limits(rom, tables, copies, code_end):
    """{table address: smallest byte count (terminator included) its names are copied with}."""
    found = {}
    for p in range(0, code_end, 2):
        op = u16(rom, p)
        if op >> 11 != 9:  # ldr rX, [pc, #imm]
            continue
        value = u32(rom, ((p + 4) & ~3) + (op & 0xFF) * 4) - texttables.GBA
        table = next((t for t in tables if t.addr <= value <= t.slots[-1] and (value - t.addr) % 4 == 0), None)
        if not table:
            continue
        count = None
        for q in range(p + 2, p + 80, 2):  # the next copy call, and the `movs r2, #count` before it
            a, b = u16(rom, q), u16(rom, q + 2)
            if a >> 8 == 0x22:
                count = a & 0xFF
            elif a >> 8 in (0xBC, 0xBD) or a >> 7 == 0x8E:  # pop / bx: end of the function
                break
            elif a >> 11 == 0x1E and b >> 11 == 0x1F:  # bl
                off = (a & 0x7FF) << 12 | (b & 0x7FF) << 1
                if q + 4 + (off - 0x800000 if off & 0x400000 else off) in copies:
                    if count and count > 3:  # 3 = a medal's skill-id triple, copied after the table is loaded
                        found[table.addr] = min(count, found.get(table.addr, 0xFF))
                    break
    return found


@pytest.fixture(params=GAMES)
def game(request):
    version.select(request.param)
    v = version.current()
    rom = v.rom.read_bytes()
    tables = [t for t in texttables.find_tables(rom) if t.addr]
    limits = copy_limits(rom, tables, {version.at(c) for c in COPIES}, version.at(texttables.CODE_END))
    yield v, tables, limits
    version.select(version.BASE)


def test_known_copy_lengths(game):
    _, _, limits = game
    assert limits[version.at(KINDS)] == 12  # robattle part picker (0x08017926), 11 object slots
    assert limits[version.at(SKILLS)] == 17  # robattle Medaforce list (0x08017F2C), medal screen; 16 object slots


def test_names_keep_their_terminator(game):
    v, tables, limits = game
    table_of = {slot: t.addr for t in tables for slot in t.slots}
    en = rombuild.en_table()
    checked, long = 0, []
    for _, slots, text in rombuild.load_script("en", v.script):
        size = len(en.encode(text))
        for addr in {table_of[s] for s in slots if s in table_of} & set(limits):
            checked += 1
            if size > limits[addr]:
                long.append(f"{addr:06X} {text}: {size} bytes, the copy keeps {limits[addr]}")
    assert checked > 500
    assert not long, "\n".join(long)


def test_lint_budget_is_no_looser_than_the_copy():
    v = version.VERSIONS[version.BASE]
    if not v.rom.is_file():
        pytest.skip("no Kuwagata dump")
    rom = v.rom.read_bytes()
    limits = copy_limits(rom, [t for t in texttables.find_tables(rom) if t.addr], COPIES, texttables.CODE_END)
    win = lint.load_windows()
    loose = []
    for addr, count in limits.items():
        name, variant = lint.variant_for(win, f"{addr:06X}", "fe")
        if variant["bytes"] > count - 1:
            loose.append(f"{addr:06X} {name}: budget {variant['bytes']}, the copy keeps {count - 1} + FE")
    assert not loose, "\n".join(loose)
