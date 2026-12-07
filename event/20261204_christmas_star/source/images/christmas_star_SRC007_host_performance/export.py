"""Pack full-pose drawings into 600 x 750 RGBA frames at 12 Hz, one drawing per time sample."""
import argparse
import importlib.util
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt

ROOT = Path(__file__).resolve().parent
EVENT = ROOT.parents[2]
HELPER = ROOT.parent / 'christmas_star_SRC005_cheer_jump/finish.py'
SPEC = importlib.util.spec_from_file_location('jump_material', HELPER)
material = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(material)
material.CROWN = {}
material.REGISTER = {1: .90, 2: .45, 3: .10, 12: .10, 13: .46, 14: .90}
ACTIONS = {'idle-wave':71, 'idle-tree':72, 'idle-beat':73, 'anticipation':74,
           'win-clap':75, 'win-arms':76, 'raised-palms':77, 'listen':78, 'win-yes':79}
NEUTRAL = ROOT.parent / 'christmas_star_SRC003_continuous_motion/base-frame.png'


def isolate(cell, action):
    rgb = cell[:, :, :3].copy()
    original = cell[:, :, 3].astype('float32') / 255
    rim = np.concatenate((original[0], original[-1], original[:, 0], original[:, -1]))
    if action == 'win-yes':
        # This drawing carries a translucent rose backdrop below alpha 0.36.
        # Recover coverage from its native matte, including fingers and curls.
        alpha = np.clip((original - .40) / .55, 0, 1)
        solid = original > .89
        nearest = distance_transform_edt(~solid, return_distances=False, return_indices=True)
        rgb = np.where(((alpha > 0) & (alpha < .9))[:, :, None], rgb[tuple(nearest)], rgb)
    elif np.median(rim) < .10 and action != 'listen':
        alpha = np.clip((original - .012) / .974, 0, 1)
    else:
        # Some source sheets carry a pale backing in their alpha. Solve it
        # on the native grid before scaling, including white fur near the hem.
        background = np.median(rim)
        mask = np.full(original.shape, cv2.GC_PR_BGD, np.uint8)
        mask[original >= max(.86, background+.075)] = cv2.GC_PR_FGD
        mask[original >= .977] = cv2.GC_FGD
        mask[(original <= background+.012) & (rgb.min(2) >= 236)] = cv2.GC_BGD
        # Fingertips and the soft pink palms are less opaque than dark velvet.
        # Their local warm saturation is still unmistakable against this backing.
        red,green,blue = np.moveaxis(rgb.astype('int16'),2,0)
        warm = (red>185) & (red-blue>29) & (red-green>15) & (original>background+.035)
        mask[warm] = cv2.GC_FGD
        mask[0,0] = cv2.GC_BGD
        cv2.setRNGSeed(271)
        cv2.grabCut(rgb, mask, None, np.zeros((1,65)), np.zeros((1,65)), 4, cv2.GC_INIT_WITH_MASK)
        binary = (mask % 2).astype('uint8')
        softened = cv2.GaussianBlur(binary.astype('f'), (0,0), .93)
        alpha = np.clip((softened-.23)/.54, 0, 1)
        inner = cv2.erode(binary,np.ones((3,3),np.uint8)).astype(bool)
        nearest = distance_transform_edt(~inner,return_distances=False,return_indices=True)
        edge = rgb[tuple(nearest)]
        rgb = np.where((alpha>0)[:,:,None] & (alpha<.92)[:,:,None],edge,rgb)
    # Keep the character and antialias, dropping isolated extraneous pixels.
    count, labels, stats, _ = cv2.connectedComponentsWithStats((alpha>.18).astype('uint8'))
    if count < 2: raise ValueError('No character found')
    keep = (labels == 1+stats[1:,4].argmax()).astype('uint8')
    alpha *= cv2.dilate(keep, np.ones((5,5),np.uint8))
    return np.dstack((rgb.astype('f') / 255 * alpha[:,:,None], alpha))


def registration(cell):
    a = cell[:,:,3]>.78
    y,x = np.where(a)
    sole = y.max()
    boot = np.where(a & (np.indices(a.shape)[0] >= sole-6))[1]
    foot = .5*(boot.min()+boot.max())
    # Exclude raised fingers when locating the crown.
    center = np.indices(a.shape)[1]
    central = a & (np.abs(center-foot)<.13*cell.shape[1])
    crown = np.where(central)[0].min()
    return foot,sole,crown


def export(name):
    sheet = np.array(Image.open(ROOT / (name+'.png')).convert('RGBA'))
    h,w = sheet.shape[:2]
    cells=[isolate(sheet[r*h//4:(r+1)*h//4,c*w//4:(c+1)*w//4], action=name)
           for r in range(4) for c in range(4)]
    anchors=[registration(cell) for cell in cells]
    neutral=material.read(NEUTRAL)
    matcher=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)
    matcher.setFinestScale(0)
    nominal=np.median([anchors[i][1]-anchors[i][2] for i in (0,1,14,15)])
    atlas=Image.new('RGBA',(2400,3000))
    destination=ROOT/(name+'-frames')
    destination.mkdir(exist_ok=True)
    shadow=neutral.copy()
    shadow[(material.Y<666)|(shadow[:,:,3]>.62)] = 0
    for i,(cell,(foot,sole,crown)) in enumerate(zip(cells,anchors)):
        if i in (0,15):
            frame=Image.open(NEUTRAL).convert('RGBA')
        else:
            # Use a common lens, with almost-neutral drawings registered to
            # the shared crown and floor at the entry and exit of the motion.
            if name == 'idle-beat':
                # The free boot deliberately moves across the camera. Keep the
                # neutral camera center instead of following the feet midstep.
                foot = (anchors[0][0] + anchors[-1][0]) / 2
            native_height=sole-crown
            settle={1:.96,2:.70,3:.28,12:.28,13:.70,14:.96}.get(i,.15)
            scale=648/(nominal + (native_height-nominal)*settle)
            coords=np.dstack((foot+(material.X-300)/scale,sole+(material.Y-689)/scale))
            placed=cv2.remap(cell,coords.astype('f'),None,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT)
            placed=np.clip(placed,0,1)
            placed += shadow * (1-placed[:,:,3:])
            polished=material.finish(placed,neutral,i,matcher)
            frame=material.encode(polished)
        frame.save(destination/f'{i:03d}.png')
        atlas.paste(frame,(i%4*600,i//4*750))
    file=EVENT/f'assets/images/mascot/christmas_star_IMG{ACTIONS[name]:03d}_{name}.webp'
    if name == 'listen': file = ROOT / 'listen-archived-atlas.webp'
    atlas.save(file,lossless=True,exact=True,method=4)
    print(name,w,h,file.stat().st_size,flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('actions',nargs='*')
    cv2.setNumThreads(2)
    for action in parser.parse_args().actions or ACTIONS: export(action)
