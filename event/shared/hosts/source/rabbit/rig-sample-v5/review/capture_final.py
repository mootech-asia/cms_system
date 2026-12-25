import sys,json,time,base64,threading,http.server,functools
from pathlib import Path
from playwright.sync_api import sync_playwright
D=Path(__file__).parent;O=D/'final_v5';O.mkdir(exist_ok=True)
port=8908
server=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(D.parent)))
threading.Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/tmp/chromium',headless=True,args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-dev-shm-usage'])
 page=b.new_page(viewport={'width':780,'height':844},device_scale_factor=1);page.on('pageerror',lambda e:print('PAGE ERROR',e,flush=True))
 page.goto(f'http://127.0.0.1:{port}/review/final.html');page.wait_for_function('window.ready===true',timeout=60000)
 meta=page.evaluate('window.meta');print(json.dumps(meta,indent=2),flush=True);(O/'glb_meta.json').write_text(json.dumps(meta,indent=2))
 def capture(name,call,args,fmt='png'):
  data=page.evaluate('([call,args,fmt])=>{window[call](...args);return document.querySelector("canvas").toDataURL("image/"+fmt,.91).split(",")[1]}',[call,args,fmt])
  (O/name).write_bytes(base64.b64decode(data))
 for c,t in [('idle',0),('joy_big',.50),('joy_big',.96),('joy_big',1.40)]:
  capture(f'game_{c}_{t:.2f}.png','draw',[c,t]);print('GAME',c,t,flush=True)
 page.evaluate('window.setMode("face")')
 for val in [0,.5,1]:capture(f'face_{val}.png','expression',[val])
 page.evaluate('window.setMode("video")')
 # reset active state after manually editing morphs; switch clip first.
 for clip,dur in [('joy_big',3),('idle',4)]:
  out=O/clip;out.mkdir(exist_ok=True)
  for i in range(round(dur*24)):
   capture(f'{clip}/{i:03}.jpg','draw',[clip,i/24],'jpeg')
   if i%24==0:print(clip,i,flush=True)
  print('COMPLETE',clip,len(list(out.glob('*.jpg'))),flush=True)
 b.close()
