import json,os,sys,urllib.request
os.makedirs("tex",exist_ok=True)
from concurrent.futures import ThreadPoolExecutor
A=json.load(open('ph.json'))
names='''leafy_grass grass_ground sparse_grass withered_grass forest_floor forest_leaves_02 grass_path_2 aerial_grass_rock
asphalt_02 asphalt_04 clean_asphalt worn_asphalt aerial_asphalt_01 road_damaged_clean asphalt_track running_track brushed_concrete grooved_concrete_driveway concrete_floor_worn_001 concrete_pavement concrete_pavers concrete_wall_008
dirt dirt_floor brown_mud brown_mud_03 mud_cracked_dry_03 dry_ground_01 gravel_floor gravel_road gravel_stones coast_sand_01 coast_sand_04 damp_sand damp_beach_sand aerial_beach_01 coast_sand_rocks_02 rocks_ground_02 farm_furrows red_laterite_soil_stones aerial_rocks_02 wood_chips pebble_ground_01 park_dirt
red_brick_pavers herringbone_pavement cobblestone_floor_04 patio_tiles hexagonal_concrete_paving brick_pavement_02
wood_floor_deck weathered_planks laminate_floor_02 diagonal_parquet herringbone_parquet oak_veneer_01 walnut_veneer white_maple_veneer black_oak_veneer wood_planks_grey plywood oak_wood_planks rough_wood wood_table_001
marble_01 marble_tiles granite_tile floor_tiles_06 blue_floor_tiles_01 interior_tiles large_grey_tiles terrazzo_tiles dirty_carpet square_tiles_02 checkered_pavement_tiles
clay_roof_tiles_02 roof_slates_02 grey_roof_tiles_02 grey_roof_01 roof_tiles_14 red_slate_roof_tiles_01 ceramic_roof_01 bitumen corrugated_iron_02 corrugated_iron box_profile_metal_sheet rusty_metal_02 metal_plate blue_metal_plate thatch_roof_angled roof_07 roof_09
rusty_painted_metal green_metal_rust container_side concrete_floor_painted
brown_leather leather_white leather_red_02 fabric_pattern_07 rough_linen cotton_jersey denim_fabric denim_fabric_03 jersey_melange wool_boucle velour_velvet curly_teddy_natural terry_cloth poly_wool_herringbone hessian_230 floral_jacquard knitted_fleece gingham_check ribbed_corduroy caban
palm_tree_bark bark_brown_02 pine_bark rock_face rock_boulder_dry white_stucco red_brick_03 white_plaster_02 rock_08'''.split()
names+=sys.argv[1:]
def get(u,p):
    if os.path.exists(p):return
    r=urllib.request.Request(u,headers={'User-Agent':'art-tool'})
    d=urllib.request.urlopen(r,timeout=60).read();open(p,'wb').write(d)
def one(n):
    try:
        if n not in A: return n+' MISSING'
        r=urllib.request.Request('https://api.polyhaven.com/files/'+n,headers={'User-Agent':'art-tool'})
        f=json.load(urllib.request.urlopen(r,timeout=60))
        for k,s in(('Diffuse','c'),('nor_gl','n'),('Rough','r')):
            if k in f: get(f[k]['2k']['jpg']['url'],f'tex/{n}_{s}.jpg')
            else: print(n,'no',k,list(f)[:12])
    except Exception as e: return f'{n} {e}'
with ThreadPoolExecutor(12) as ex:
    for r in ex.map(one,names):
        if r:print(r)
json.dump({n:(A[n].get('dimensions') or [2000,2000])[0]/1000 for n in names if n in A},open('dims.json','w'))
get('https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/kloofendal_48d_partly_cloudy_puresky_2k.hdr','tex/sky.hdr')
# ambientCG photo scans and the sky
import io,zipfile
def acg(n):
    if os.path.exists(f'tex/{n}_c.jpg'): return
    r=urllib.request.Request(f'https://ambientcg.com/get?file={n}_2K-JPG.zip',headers={'User-Agent':'art-tool'}); z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(r,timeout=90).read()))
    for k,s in(('Color','c'),('NormalGL','n'),('Roughness','r')):
        for f in z.namelist():
            if f.endswith(k+'.jpg'): open(f'tex/{n}_{s}.jpg','wb').write(z.read(f))
for n in 'Asphalt012 Asphalt025C Asphalt031 Carpet015 Concrete034 Grass001 Grass002 Grass003 Grass004 Grass005 Grass008 Gravel022 Ground003 Ground027 Ground033 Ground037 Ground054 Ground080 Planks012 Planks021 Planks037A Road007 RoofingTiles013A Snow004 Tiles074 WoodFloor051'.split(): acg(n)
get('https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/2k/kloofendal_48d_partly_cloudy_puresky_2k.hdr','tex/sky.hdr')
