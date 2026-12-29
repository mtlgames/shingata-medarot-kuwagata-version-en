Shingata Medarot: Kabuto Version - English translation patch v1.1
===================================================================

Unofficial fan translation of Shingata Medarot: Kabuto Version (Game Boy Advance, Imagineer, 2004).
No ROM is included and none will be provided: patch your own dump of the Japanese game.
This patch is for the Kabuto Version only; the Kuwagata Version has its own patch.

New in v1.1
-----------
Fixed: in a robattle the opponents' Medabots could leave the screen, and after it the player could not walk. 23 English
names were too long for the battle menu and overwrote game memory; they are now shorter (for example "Perfect Def").
The bug was reported on the Kuwagata Version by jpmedabots-lgtm (thank you); the Kabuto Version had it too.
Updating from v1.0: apply this patch to a clean Japanese ROM, not to the v1.0 ROM. Keep your in-game save (.sav/.srm);
do not load an emulator savestate made on v1.0. If you saved while the player was stuck, go back to an earlier save.

What you need
-------------
The Japanese ROM (No-Intro: "Shingata Medarot - Kabuto Version (Japan)"):
  Size   8,388,608 bytes
  CRC32  54AF534D
  MD5    7ab12db7382122998aaf2756dcbac498
  SHA-1  c14e7612698342ccd495e4aef764d4083c5a4765
Check it with any hash tool (or https://www.marcrobledo.com/RomPatcher.js/, which shows the hashes). A different
dump, a headered copy or an already-patched ROM will not work.

How to patch
------------
Apply Shingata_Medarot_Kabuto_EN_v1.1.bps with Rom Patcher JS (in the browser), Floating IPS (flips) or beat.
The patched ROM is 9,437,184 bytes, CRC32 2783157B.

Playing
-------
Tested in MesenCE with the official GBA BIOS, and the v1.1 battle fix also in mGBA 0.11.0; any accurate GBA emulator
or a flash cart should work. The fix was tested in the tournament battle started directly from a new game, not from a
real Kabuto tournament save.
Start from a cold boot: emulator savestates made on the Japanese game or on v1.0 carry its old text.

What is translated
------------------
- All dialogue: the Shingata story and the retained Ikki story, signs and books.
- Menus, items, parts, Medals, skills, battle messages, tutorials, system messages.
- Graphics with text (menu tabs, headers, shop options, minigame banners), the name-entry grid, the staff credits.
- The title logo, redrawn in English (SHIN GATA MEDAROT) in the original's style; the "Kabuto Version" subtitle
  was already in English.
- The Kabuto Version's own lines: the Kabuto Medal, the rhino beetle, the starter Medabot's parts tutorial.

Known issues
------------
- A save made in v1.0 while the player was stuck after a robattle may be damaged; go back to an earlier one.
- "Medaforce Double" is slightly wider than its box in the battle menu.
- Some names are shortened to fit the game's own limits: two encyclopedia topic titles ("Speed & Mobility",
  "MedalPart Affinity"), 20 weapon kinds in the battle menu and 3 Medal skills.
- Small drawing flaws, already in v1.0 and to be fixed in a later version:
  - Medaroad Race: a row of stray marks to the right of the title.
  - Parts shop: a small white tick to the right of the title; the OK label sits about 3 pixels low.
  - Part details: a few blue pixels under the PARTS title; the HELP label touches the START button.
  - Options: tiny marks after LONG, SHORT and ON.
  - Title menu: CONTINUE, NEW GAME and OPTIONS lack the original's dark outline.
  - Medals and battle preparation: the M of MEDALS / MEDABOTS is cut off slightly on the left.
  - Name entry: the title covers part of the stripe ornament beside it.
  - Baseball: the PLAY BALL! banner is slightly left of centre.
Report bugs at https://github.com/minhnhattonthat/shingata-medarot-kuwagata-version-en/issues (say which version; a
save helps).

Credits
-------
Translation, hacking and tools: minhnhattonthat. Made with extensive AI assistance (Claude by Anthropic, and OpenAI
Codex); corrections are very welcome.
Shingata Medarot is (c) Imagineer (original concept (c) Imagineer and Natsume). This is an unofficial fan work, not
affiliated with them. Do not distribute patched ROMs.
