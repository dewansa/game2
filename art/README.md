# HLS PRO art

Gallery with every picture: https://claude.ai/artifact/Ebavu7PJZNHU1p7FaT56Eg (private to the owner until shared).

Every object in the game is a 3D model built in code and rendered from straight above in Blender. Nothing is traced or taken from another game.

## Make the pictures

```
pip install bpy numpy scipy pillow
python3 fetch.py                 # downloads the photo textures into tex/ (about 1.4 GB)
python3 run_all.py               # renders everything into out/r/
python3 run_all.py px=400 'v*'   # quick previews of the vehicles into out/p/
python3 ui/ui.py && node ui/shot.js 2 "$PWD/out/U"   # phone, logos and on-screen display
python3 page/build.py            # builds the gallery page in page/
python3 sprites.py               # cut-outs and shadows for the map creator into spr/
python3 anim.py 'n*' 'k*'        # walking, running, carrying and swimming people, walking pets
python3 pub.py                   # collects them with manifest.json (folder: $SPRITES, or out/sprites/)
```

`run_all.py sh=0/4` renders one quarter of the list, so that four can run at once. Pictures that already exist are skipped unless you add `-f`.

## Where things are

| File | What it draws | Numbers |
|---|---|---|
| `veh.py`, `cars.py` | Cars and pickups | v01 to v41 |
| `veh2.py` | Trucks, buses, trailers, RVs, emergency | v42 to v60 |
| `fun.py` | Stunt vehicles, birds, puppy, dolphin, toys and surprises | v61 to v63, k12 to k19, p107 to p115 |
| `boats.py` | Boats | b01 to b10 |
| `bld.py`, `com.py` | Homes, commercial buildings | h, c |
| `nat.py` | Textures, water, plants | t, w, g |
| `props.py` | Street and yard objects | p01 to p69 |
| `home.py` | Furniture, items, rooms | f, i, r |
| `new.py` | Small street things, shop furniture, shop interiors, empty floor plans, more NPC buildings | p70+, f49+, r06+, c27+ |
| `plans.py` | Outer walls of every building, RV and trailer | |
| `ppl.py` | People, pets | n, k |
| `fx.py` | Weather and effects, page 1 scene | e, s01 |
| `ui/ui.py` | Phone, logos, display | u |
| `lib.py`, `reg.py` | Shared materials, shapes, camera, light | |

## Cut-outs for the map creator

`spr/ID.webp` is the object on a transparent background, `spr/ID.shadow.webp` its shadow for eight sun directions (4 by 2 cells, starting with the sun in the upper left and turning 45 degrees counterclockwise each step), and `spr/ID.json` its size in meters. Textures are saved as tiles that repeat without a seam.

Vehicles are drawn in neutral grey with `ID.mask.webp`, whose alpha is the share of paint in each pixel: `pixel = base*(1-a) + base*a*color/#d2d4d6`. `paint.py` lists realistic colors for each model. Moving people are 8 frames in one row, and the player also has masks (red skin, green top, blue pants) and separate hair and hats. `even.py` takes the large light and dark patches out of the ground tiles. `pub.py` adds the outline (`plan`) and front `door` of each building.

`vehicles.json` holds the agreed vehicle names and is a copy of `docs/vehicles.json`. v27 and v38 are retired. Numbers are never reused.

## Icon credits

The icons on roofs are [Material Icons](https://github.com/google/material-design-icons) by Google, Apache License 2.0 (`icons/LICENSE`).

## Texture credits

The ground, wood, fabric and roof surfaces are photo scans under the CC0 license (free to use, no credit needed) from [Poly Haven](https://polyhaven.com/license) and [ambientCG](https://docs.ambientcg.com/license/). `fetch.py` lists every one. The sky light is `kloofendal_48d_partly_cloudy_puresky` from Poly Haven, also CC0.
