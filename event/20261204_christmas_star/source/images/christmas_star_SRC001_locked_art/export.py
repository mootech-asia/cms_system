"""Export registered native poses and size-preserving UI from the retained artwork."""
from pathlib import Path
import json
from PIL import Image, ImageOps

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parents[2]
DURATIONS = [83, 83, 84] * 8
MOTIONS = ['idle-1', 'idle-2', 'idle-3', 'anticipation', 'win-1', 'win-2', 'win-3']

def normalized(tile):
    # Reject a matte instead of treating a studio background as transparent.
    assert tile.getpixel((0, 0))[3] < 12, 'Nontransparent cell background'
    alpha = tile.getchannel('A').point(lambda a: 0 if a < 8 else a)
    tile.putalpha(alpha)
    boots = [(x, y) for y in range(200, 256) for x in range(35, 246)
             if (lambda c: c[3] > 190 and c[0] > c[1] * 1.3 and c[0] > c[2] * 1.15)(tile.getpixel((x, y)))]
    assert boots
    center = (min(x for x, y in boots) + max(x for x, y in boots)) / 2
    bottom = max(y for x, y in boots)
    result = Image.new('RGBA', (400, 500))
    result.alpha_composite(tile.resize((461, 461), Image.Resampling.LANCZOS),
                           (round(200 - center * 1.8), round(460 - bottom * 1.8)))
    return result

def export_motion():
    base = Image.open(SOURCE / 'base-frame.png').convert('RGBA')
    base.putalpha(base.getchannel('A').point(lambda a: 0 if a < 8 else a))
    base.save(SOURCE / 'base-frame.png')
    base.save(ROOT / 'assets/images/mascot/christmas_star_IMG019_poster.webp', lossless=True)
    info = []
    for k, name in enumerate(MOTIONS):
        sheet = Image.open(SOURCE / (name + '.png')).convert('RGBA')
        frames = [normalized(sheet.crop((i % 6 * 256, i // 6 * 256, i % 6 * 256 + 256, i // 6 * 256 + 256))) for i in range(24)]
        frames[0] = base.copy()
        frames[-1] = base.copy()
        directory = SOURCE / (name + '-frames')
        directory.mkdir(exist_ok=True)
        atlas = Image.new('RGBA', (1200, 1000))
        for i, frame in enumerate(frames):
            frame.save(directory / f'{i:03d}.png')
            atlas.alpha_composite(frame.resize((200, 250), Image.Resampling.LANCZOS), ((i % 6) * 200, (i // 6) * 250))
        path = ROOT / f'assets/images/mascot/christmas_star_IMG{45+k:03d}_{name}-atlas.webp'
        atlas.save(path, lossless=True, method=6)
        frames[0].save(SOURCE / (name + '.webp'), save_all=True, append_images=frames[1:], duration=DURATIONS, loop=0, lossless=True, method=6)
        bounds = [f.getchannel('A').point(lambda a: 255 if a > 16 else 0).getbbox() for f in frames]
        assert all(b and b[0] >= 8 and b[1] >= 8 and b[2] <= 392 and b[3] <= 492 for b in bounds), (name, bounds)
        info.append({'name': name, 'frames': 24, 'fps': 12, 'durationMs': sum(DURATIONS),
                     'frameDurationsMs': DURATIONS, 'sameEndpoints': frames[0].tobytes() == frames[-1].tobytes(),
                     'distinctFrames': len({f.tobytes() for f in frames}), 'sourceCanvas': [400, 500],
                     'runtimeTile': [200, 250], 'runtimeAtlas': [1200, 1000], 'bytes': path.stat().st_size,
                     'registration': 'translation by boot soles, one fixed scale for every frame; no optical flow or blending'})
    (ROOT / 'docs/MOTION_EXPORTS.json').write_text(json.dumps(info, indent=2) + '\n')
    return info

def export_ui():
    image = Image.open(SOURCE / 'ui.png').convert('RGBA')
    specs = [((25, 45, 1510, 400), 'IMG002_btn-primary', (400, 110)),
             ((30, 495, 1500, 685), 'IMG023_period-badge', (480, 64)),
             ((30, 775, 1510, 940), 'IMG028_ticker-bar', (690, 64))]
    for crop, name, size in specs:
        art = image.crop(crop)
        # Fit the physical silhouette, retain a small padding; never stretch a bevel.
        mask = art.getchannel('A').point(lambda a: 255 if a > 200 else 0)
        bbox = mask.getbbox()
        assert bbox
        art = art.crop((max(0, bbox[0]-3), max(0, bbox[1]-3), min(art.width, bbox[2]+3), min(art.height, bbox[3]+3)))
        art.thumbnail((size[0]-4, size[1]-4), Image.Resampling.LANCZOS)
        out = Image.new('RGBA', size)
        out.alpha_composite(art, ((size[0]-art.width)//2, (size[1]-art.height)//2))
        out.save(ROOT / f'assets/images/ui/christmas_star_{name}.webp', lossless=True, method=6)

def export_static():
    props = Image.open(SOURCE / 'props.png').convert('RGBA')
    specs = [((0, 0, 515, 580), 'scene/IMG039_tree', (680, 800)),
             ((1040, 0, 1536, 590), 'ui/IMG022_modal-bg', (600, 760)),
             ((530, 20, 1020, 555), 'ui/IMG016_loading-emblem', (480, 480))]
    for crop, name, size in specs:
        art = props.crop(crop)
        art = art.crop(art.getchannel('A').point(lambda a: 255 if a > 210 else 0).getbbox())
        scale = min((size[0]-16)/art.width, (size[1]-16)/art.height)
        art = art.resize((round(art.width*scale), round(art.height*scale)), Image.Resampling.LANCZOS)
        out = Image.new('RGBA', size)
        out.alpha_composite(art, ((size[0]-art.width)//2, (size[1]-art.height)//2))
        folder, filename = name.split('/')
        out.save(ROOT / f'assets/images/{folder}/christmas_star_{filename}.webp', lossless=True, method=6)
    art = props.crop((530, 20, 1020, 555))
    art = art.crop(art.getchannel('A').point(lambda a: 255 if a > 16 else 0).getbbox())
    art.thumbnail((184, 184), Image.Resampling.LANCZOS)
    out = Image.new('RGBA', (192, 192))
    out.alpha_composite(art, ((192-art.width)//2, (192-art.height)//2))
    out.save(ROOT / 'assets/images/icons/christmas_star_IMG040_gift.webp', lossless=True)
    Image.open(SOURCE / 'stage.png').resize((750, 1000), Image.Resampling.LANCZOS).save(
        ROOT / 'assets/images/scene/christmas_star_IMG026_stage-bg.webp', quality=90)
    titles = Image.open(SOURCE / 'titles.png').convert('RGBA')
    for i, (locale, top, bottom) in enumerate([('en', 0, 500), ('ko', 500, 1000), ('th', 1000, 1536)]):
        art = titles.crop((0, top, 1024, bottom))
        art = art.crop(art.getchannel('A').point(lambda a: 255 if a > 16 else 0).getbbox())
        art.thumbnail((682, 232), Image.Resampling.LANCZOS)
        out = Image.new('RGBA', (690, 240))
        out.alpha_composite(art, ((690-art.width)//2, (240-art.height)//2))
        out.save(ROOT / f'assets/images/title/christmas_star_IMG{29+i:03d}_title-{locale}.webp', lossless=True)
    art = ImageOps.fit(Image.open(SOURCE / 'share-hero.png').convert('RGB'), (1200, 630), Image.Resampling.LANCZOS)
    art.save(ROOT / 'assets/images/share/christmas_star_IMG025_share-preview.jpg', quality=90)
    art = Image.open(SOURCE / 'mall-products.png')
    for i, tier in enumerate(['single', 'ten', 'value', 'vip']):
        art.crop((i % 2*768, i // 2*512, i % 2*768+768, i // 2*512+512)).save(
            ROOT / f'assets/images/mall/christmas_star_IMG{35+i:03d}_mall-{tier}.webp', quality=92, method=6)

if __name__ == '__main__':
    export_static()
    export_ui()
    print(json.dumps(export_motion(), indent=2))
