# usage: python tools/shot.py out.png,view,time,width,height   (run from the repo folder)
import sys,asyncio
from playwright.async_api import async_playwright
from pathlib import Path
async def main(jobs):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=d3d11","--enable-gpu","--ignore-gpu-blocklist"])
        async def one(j):
            out,view,time,w,h=j.split(',');pg=await b.new_page(viewport={'width':int(w),'height':int(h)})
            errs=[];pg.on('console',lambda m:errs.append(m.text) if m.type in('error','warning') else None);pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto(Path('index.html').resolve().as_uri()+'#'+view);await pg.wait_for_function("document.getElementById('wait').style.opacity==='0'",timeout=50000)
            await pg.click('#t-'+time);await pg.wait_for_timeout(3300);await pg.screenshot(path=out)
            print(j,[e[:900] for e in errs[:4]]);await pg.close()
        for j in jobs: await one(j)
        await b.close()
asyncio.run(main(sys.argv[1:]))
