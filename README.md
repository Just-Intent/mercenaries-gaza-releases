# Mercenaries: Gaza

The first total-conversion mod for *Mercenaries: Playground of Destruction*, built
with [Foundry](https://github.com/Just-Intent/mercenaries-foundry), the game's first
full-featured world editor. It runs on
[Mercenaries Recompiled](https://github.com/KraftMacAndChee/Mercenaries-Recompiled),
the native Windows port of the Xbox game.

Gaza adds a new map built from the real geography of the Gaza Strip, four new
factions with their own HQs and contracts, a new Deck to hunt, and new vehicles,
landmarks, voices and sounds. You reach it from the original game's South: a
pilot at the Allied HQ flies you in.

**This is an alpha.** Expect bugs, rough edges and unfinished content.

## Please read first

Mercenaries: Gaza is a work of fiction. The map uses real places; the war, its
characters and its events are invented. The mod endorses no side, faction,
government or cause, and is not affiliated with Electronic Arts, Pandemic Studios
or LucasArts. It depicts war and violence and is meant for adult players. The full
disclaimer is in `mods/Mercenaries Gaza/DISCLAIMER.md` in the download.

## What you need

- Windows 10 or 11, 64-bit.
- Your own **USA retail Xbox** copy of *Mercenaries: Playground of Destruction* as
  an ISO. No game data is included, and a PS2 disc won't work.
- A few GB of free disk space.

## Installing

1. Download the zip from [Releases](../../releases).
2. Unzip it into **its own new folder** somewhere you can write to (not Program
   Files). Don't unzip it over an existing Mercenaries Recompiled install. It
   carries its own build of the port, which Gaza needs (see below).
3. Run `Mercenaries Recompiled.exe` and pick your Mercenaries ISO when it asks.
   The launcher extracts and checks the game data once.
4. Choose **Launch Modded**. The first modded launch builds Gaza from your own
   game data. This takes a few minutes; later launches are quick.
   The launcher's mod list shows a fourth entry, **Foundry Mods**, unticked
   at first: that is where the build goes. Launch Modded builds it and ticks
   it for you; leave it ticked.
5. Load or start a game. Once you're in free roam, a mail tells you where to go.

The game exe is not code-signed, so Windows SmartScreen or Smart App Control may
warn about it or refuse to run it. If the launcher says the game "could not
start", that is usually why.

## Why it ships with its own build of the port

Gaza needs changes to the port that aren't in the original Mercenaries
Recompiled release: the mod loader and build tools (Foundry), larger game limits
(names, memory and script memory), streaming fixes, and vehicle and helicopter
fixes. On a stock build the mod would hang or crash. The download is a complete
game folder: the port's launcher and exe with those changes, the Foundry toolkit
(with Python), the Foundry Console plugin and the mod.

Please report problems with this download **here**, not to the upstream port's
issue tracker; its maintainers can't help with this build.

## Reporting a problem

Open an issue on this repository. Please include:

- what you were doing (contract, place, vehicle) and what went wrong,
- the logs: run `Collect-Logs.cmd` in the game folder and attach the newest zip in
  `Foundry Logs`,
- if the game froze: leave it open, run `Freeze-Snapshot.cmd`, then attach the
  newest zip.

## Updating

Unzip a newer release over the same folder. Your imported game data and saves
stay.

## Development timeline

From the first line of the toolkit to the first alpha took about seven weeks, all
in 2026.

| Date | Milestone |
| --- | --- |
| 7 November | Work starts on Foundry, with tools to read the game's archives. |
| 8 November | First edits show up in the game: text, models, textures and objects. The 3D world editor follows the same day, with a live link to the running game. |
| 15 November | The first brand-new map is entered in the game. |
| 16 November | Mercenaries: Gaza begins. |
| 17 November | Ground from real map data, and the first landmarks at their real positions. |
| 18 November | The first of Gaza's own vehicles. |
| 19 November | Enterable HQs, the first contracts and the first cards of the new Deck. |
| 27 November | The tunnel, new outposts and roadside checkpoints. |
| 5 December | Work starts on the voices. |
| 19-20 December | Helicopters, drones and vehicles remodelled in more detail. |
| 21-22 December | News broadcasts, a city that gets worse as the war goes on, events you can't stop, the dead that stay, the dead counted on the pay screen, and Gaza's own loading pictures, ExOps invoices among them. |
| Christmas | The first public alpha. |

## Credits and licences

- **Mercenaries Recompiled** by KraftMacAndChee (MIT), building on sp00nz's
  [xboxrecomp](https://github.com/sp00nznet/xboxrecomp). This release's port, with
  Gaza's and Foundry's changes:
  [Just-Intent/Mercenaries-Recompiled](https://github.com/Just-Intent/Mercenaries-Recompiled).
- **Foundry**, the modding toolkit the mod is built with (MIT):
  [Just-Intent/mercenaries-foundry](https://github.com/Just-Intent/mercenaries-foundry).
- **Map data:** © OpenStreetMap contributors, under the Open Database License
  (https://www.openstreetmap.org/copyright); elevation from the Mapzen/AWS Terrain
  Tiles (SRTM, GMTED, ETOPO1 and others); land cover from ESA WorldCover 2021
  (CC BY 4.0) and Copernicus Sentinel-2 data.
- **Voices** are generated speech (ElevenLabs), not recordings of real people.
- **Sounds and textures** from Wikimedia Commons, Freesound and ambientCG, all
  CC0.
- The full list is in `mods/Mercenaries Gaza/CREDITS.md` in the download; the
  port's and Python's licences are in `licenses/`, `compat/`, `tools/` and
  `foundry/python/`.

*Mercenaries* and its names and marks belong to their owners. This is an
unofficial fan project.
