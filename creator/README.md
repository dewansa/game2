# HLS PRO map creator

The tool for building the island. Open it here (private to the owner until shared): https://claude.ai/artifact/Cvt5NuHn6RfeNk6N7314Fx

It runs in any browser, by touch or mouse. There is no build step for the code: plain modules in `web/js`.

## Run and test

```
pip install pillow numpy
python3 tools/build_assets.py      # packs the art into web/p (not in git) and web/catalog.json
./serve.sh                         # http://localhost:8123, maps are saved in this browser only
node tests/use.js                  # taps and drags through every tool on a phone-size screen
node tests/sync.js                 # two devices sharing one online store
node tests/scene.js d /tmp/d       # pictures of a sample town (d computer, m phone)
```

`build_assets.py` reads the cut-outs in `/mnt/project-files/art/sprites` and uses the gallery picture as a stand-in for any id that has none yet. Run it again when art changes. Maps store only art ids, so new or replaced pictures never break a saved map, and a retired id stays drawable.

## Files

| File | What it does |
|---|---|
| `store.js` | The map records, undo, ground grid, map file |
| `sync.js` | Saving: this browser first, then the online database |
| `ground.js` | Painted ground, water and coast (WebGL) |
| `roads.js` | Streets: lanes, turn lanes, curves, intersections, markings |
| `traffic.js` | Test traffic and the neighborhood car mix |
| `draw.js` | Objects, surfaces, walls |
| `tools.js`, `panels.js`, `app.js` | Tools, menus, camera and input |
| `art.js` | Catalog and picture loading |

## The map file

"Save to a file" writes `hls-pro-map` JSON. The online database holds the same records in parts, at `maps/MAP/parts/PART` with the JSON text in `v`.

Units are meters, x to the right and y down. Angles are degrees clockwise. `sp` says where a record is: `w` for the island, or `OBJECT:FLOOR` for a floor plan, measured from the middle of that building. On every record `n` is its name and **`d` is the person's description for Claude**.

- `ground`: chunks of 128 × 128 cells, 2 m each, 16 chunks per row. Each is base64 of pairs: material number, then run length (7 bits per byte, low first). Missing chunks are sea. `materials` lists the art ids by number.
- `objs`: `k` art id, `x y r` place and turn, `s` size. Homes and buildings: `use` is `npc` (closed), `in` or `buy`, with price `pr`. Vehicles: `who` is `start`, `sale`, `job` or `own`. People: `does`, path `rt`, and `start` on the player.
- `nodes`, `segs`: street points and the stretches between them, from `na` to `nb`, with bend point `c`. `f` and `b` are lanes from na to nb and back, `lw` lane width, `ctr` the middle (`none dash solid double turn median`), and `sw pk bk cb` + `F` (right side) or `B` (left side) are sidewalk, parking, bike lane and curb color. `cp` holds painted parts of curbs. `pk.a`, `pk.b` are extra turn lanes and `tn.a`, `tn.b` the allowed turns per lane, from the center out, at that end. `mph` is the speed limit, `tr` how busy, `lv` 1 is a bridge. A node's `ctl` is `signals stop minor roundabout none`, or automatic if missing.
- `areas` surfaces, `zones` neighborhoods with sliders (`traf park ppl age lux`, `ty` vehicle kinds, `pp` people kinds), `routes` fixed paths, `pins` notes on the ground.
- `rooms` floor outlines, `walls` with openings `op` (doors and windows).
- `jobs`: `d` what the player does, `at` the building, `pay`, `veh`, `hrs`.
