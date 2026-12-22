Mercenaries: Gaza v0.1.0-alpha (Windows x64)
=============================================

A total-conversion mod for Mercenaries: Playground of Destruction, on the
Mercenaries Recompiled PC port. This is an alpha: expect bugs and
unfinished content.

Mercenaries: Gaza is a work of fiction set in real places. Every character
is invented, the mod endorses no side, and it is not affiliated with EA,
Pandemic Studios or LucasArts. It depicts war and violence and is meant for
adult players. See mods\Mercenaries Gaza\DISCLAIMER.md.

No game data is included. You need your own USA retail Xbox copy of
Mercenaries as an ISO.

Getting started
  1. Keep this folder on its own, somewhere you can write to (not Program
     Files, and not over another Mercenaries Recompiled install).
  2. Run "Mercenaries Recompiled.exe" and pick your Mercenaries ISO when it
     asks. It extracts and checks the game data once.
  3. Choose Launch Modded. The first modded launch builds Gaza from your
     own game data; this takes a few minutes. Later launches are quick.
  4. In free roam, a mail tells you how to get to Gaza: a pilot at the
     Allied HQ in the South flies you in.

If Windows blocks the game ("could not start" in the launcher), SmartScreen,
Smart App Control or antivirus refused the unsigned exe.

What's in this folder
  The port's launcher and game exe, with the changes Gaza needs; foundry\
  (the Foundry toolkit and Python, which build the mod on your PC); and
  three mods: mods\Mercenaries Gaza, mods\Foundry Console (in-game
  helpers and logging the mod uses) and mods\Foundry Vehicle Turning
  (helicopters turn faster on PC; keep it ticked).

Reporting a problem
  https://github.com/Just-Intent/mercenaries-gaza-releases/issues
  - Run Collect-Logs.cmd and attach the newest zip in "Foundry Logs".
  - If the game froze, leave it open, run Freeze-Snapshot.cmd, then attach
    the newest zip.
  Logging is on in developer.ini (set logging=0 to turn it off).

Updating
  Unzip a newer release over this folder. Your game data and saves stay.

Credits and licences
  Mercenaries Recompiled by KraftMacAndChee (MIT), building on sp00nz's
  xboxrecomp. This build's port: https://github.com/Just-Intent/Mercenaries-Recompiled
  Foundry (MIT, LICENSE-Foundry.txt): https://github.com/Just-Intent/mercenaries-foundry
  Map data (c) OpenStreetMap contributors, ODbL; the full list of sources is
  in mods\Mercenaries Gaza\CREDITS.md. The port's and Python's licences are
  in licenses\, compat\, tools\, SDL2-LICENSE.txt and foundry\python\.
  Mercenaries and its names and marks belong to their owners. An unofficial
  fan project.
