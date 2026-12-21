from pathlib import Path
import io, math, zipfile
import requests
import cairosvg
from PIL import Image, ImageFilter, ImageChops

OUT = Path('assets/animated')
OUT.mkdir(parents=True, exist_ok=True)
ICONS = {
    'python': ('python', '3776AB'),
    'spark': ('apachespark', 'E25A1C'),
    'databricks': ('databricks', 'FF3621'),
    'airflow': ('apacheairflow', '017CEE'),
    'kafka': ('apachekafka', '231F20'),
    'delta': ('delta', '00ADD8'),
    'dbt': ('dbt', 'FF694B'),
    'mongodb': ('mongodb', '47A248'),
    'mysql': ('mysql', '4479A1'),
    'postgresql': ('postgresql', '4169E1'),
    'bigquery': ('googlebigquery', '669DF6'),
    'duckdb': ('duckdb', 'FFF000'),
    'powerbi': ('powerbi', 'F2C811'),
    'tableau': ('tableau', 'E97627'),
    'looker': ('looker', '4285F4'),
}
SIZE, FRAMES = 96, 16

def make_frames(svg_bytes, color):
    logo_png = cairosvg.svg2png(bytestring=svg_bytes, output_width=58, output_height=58)
    logo = Image.open(io.BytesIO(logo_png)).convert('RGBA')
    # Center logo on a transparent 96x96 canvas; glow is animated independently.
    base = Image.new('RGBA', (SIZE, SIZE), (0, 0, 0, 0))
    base.alpha_composite(logo, ((SIZE-58)//2, (SIZE-58)//2))
    rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
    frames=[]
    for n in range(FRAMES):
        pulse = (math.sin(2*math.pi*n/FRAMES)+1)/2
        alpha = int(38 + 70*pulse)
        glow = Image.new('RGBA', (SIZE, SIZE), (0,0,0,0))
        # Soft halo around the logo, without changing the official mark.
        mask = base.getchannel('A').filter(ImageFilter.GaussianBlur(7))
        tint = Image.new('RGBA', (SIZE,SIZE), (*rgb, alpha))
        tint.putalpha(mask.point(lambda a: int(a*alpha/255)))
        glow.alpha_composite(tint)
        frame = Image.alpha_composite(glow, base)
        frames.append(frame.convert('RGBA'))
    return frames

for filename, (slug, color) in ICONS.items():
    url = f'https://cdn.simpleicons.org/{slug}/{color}'
    try:
        response = requests.get(url, timeout=25)
        response.raise_for_status()
        frames = make_frames(response.content, color)
        path = OUT / f'{filename}.gif'
        frames[0].save(path, save_all=True, append_images=frames[1:], duration=110, loop=0, disposal=2, transparency=0)
        print(f'Created {path}')
    except Exception as exc:
        print(f'FAILED {filename}: {exc}')
        raise

zip_path = Path('animated-data-engineering-icons.zip')
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    for path in OUT.glob('*.gif'):
        zf.write(path, Path('animated') / path.name)
print(f'\nDone: {zip_path.resolve()}')
