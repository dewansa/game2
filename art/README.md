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
```

`run_all.py sh=0/4` renders one quarter of the list, so that four can run at once. Pictures that already exist are skipped unless you add `-f`.

## Where things are

| File | What it draws | Numbers |
|---|---|---|
| `veh.py`, `cars.py` | Cars and pickups | v01 to v41 |
| `veh2.py` | Trucks, buses, trailers, RVs, emergency | v42 to v59 |
| `boats.py` | Boats | b01 to b10 |
| `bld.py`, `com.py` | Homes, commercial buildings | h, c |
| `nat.py` | Textures, water, plants | t, w, g |
| `props.py` | Street and yard objects | p |
| `home.py` | Furniture, items, rooms | f, i, r |
| `ppl.py` | People, pets | n, k |
| `fx.py` | Weather and effects, page 1 scene | e, s01 |
| `ui/ui.py` | Phone, logos, display | u |
| `lib.py`, `reg.py` | Shared materials, shapes, camera, light | |

## Texture credits

The ground, wood, fabric and roof surfaces are photo scans under the CC0 license (free to use, no credit needed) from [Poly Haven](https://polyhaven.com/license) and [ambientCG](https://docs.ambientcg.com/license/). `fetch.py` lists every one. The sky light is `kloofendal_48d_partly_cloudy_puresky` from Poly Haven, also CC0.
