# usage: python tools/test.py <outdir> <job> [job...]   (run from the repo folder)
# jobs: play (buttons, keys, tap, horn), look (drag limits), phone, calm (reduced motion), fps (run this one alone)
import sys,asyncio
from playwright.async_api import async_playwright
from pathlib import Path
out=sys.argv[1];jobs=sys.argv[2:];URL=Path('index.html').resolve().as_uri()
FPS="new Promise(r=>{let n=0,w=0,l=performance.now(),t0=l;const f=t=>{n++;w=Math.max(w,t-l);l=t;t-t0>3000?r([+(n/(t-t0)*1000).toFixed(1),Math.round(w)]):requestAnimationFrame(f)};requestAnimationFrame(f)})"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=["--use-angle=d3d11","--enable-gpu","--ignore-gpu-blocklist","--autoplay-policy=no-user-gesture-required"])
        errs=[]
        async def page(w=1200,h=675,hash='',**k):
            c=await b.new_context(viewport={'width':w,'height':h},**k);g=await c.new_page()
            g.on('pageerror',lambda e:errs.append(str(e)));g.on('console',lambda m:errs.append(m.text[:500]) if m.type=='error' else None)
            await g.goto(URL+hash);await g.wait_for_function("document.getElementById('wait').style.opacity==='0'",timeout=40000);return g
        shot=lambda g,n:g.screenshot(path=f'{out}/{n}.png')
        pressed=lambda g,i:g.get_attribute(i,'aria-pressed')
        for j in jobs:
            if j=='fps':
                g=await page();print('ready after ms',await g.evaluate('Math.round(performance.now())'));print('gpu',await g.evaluate("(()=>{const x=document.createElement('canvas').getContext('webgl'),e=x.getExtension('WEBGL_debug_renderer_info');return x.getParameter(e.UNMASKED_RENDERER_WEBGL)})()"))
                for v in('path','boat','gallery'):
                    await g.click('#v-'+v);await g.wait_for_timeout(3800);print('fps, worst ms',v,await g.evaluate(FPS),'canvas',await g.evaluate("document.getElementById('c').width"))
                await g.click('#t-storm');await g.wait_for_timeout(2800);print('fps, worst ms gallery storm',await g.evaluate(FPS))
            if j=='play':
                g=await page();await g.mouse.click(90,470);await g.wait_for_timeout(500);await shot(g,'tap')
                await g.click('#horn');await g.wait_for_timeout(3500);await shot(g,'horn');print('lamp at dusk',await pressed(g,'#lamp'))
                await g.click('#lamp');print('lamp off',await pressed(g,'#lamp'));await g.click('#t-day');print('lamp by day',await pressed(g,'#lamp'));await g.click('#t-night');print('lamp by night',await pressed(g,'#lamp'))
                await g.click('#tune');print('tune',await pressed(g,'#tune'));await g.keyboard.press('ArrowRight');await g.wait_for_timeout(1700);await shot(g,'walk');await g.wait_for_timeout(2200);print('right key ->',await g.evaluate('location.hash'))
                await g.keyboard.press('ArrowRight');await g.wait_for_timeout(1700);await shot(g,'climb');print('right key ->',await g.evaluate('location.hash'))
            if j=='look':
                for v in('path','boat','gallery'):
                    g=await page(hash='#'+v);await g.click('#t-day')
                    for n,x in(('L',1),('R',-1),('R2',-1)):
                        await g.mouse.move(600-250*x,300);await g.mouse.down();await g.mouse.move(600+250*x,300,steps=6);await g.mouse.up()
                    await g.wait_for_timeout(1500);await shot(g,f'look-{v}-R')
                    for _ in range(2):
                        await g.mouse.move(150,300);await g.mouse.down();await g.mouse.move(1050,300,steps=6);await g.mouse.up()
                    await g.wait_for_timeout(1500);await shot(g,f'look-{v}-L');await g.close()
            if j=='phone':
                g=await page(400,860,has_touch=True);await g.wait_for_timeout(1200);await shot(g,'phone-path');await g.click('#v-boat');await g.wait_for_timeout(4200);await shot(g,'phone-boat');print('sideways scroll',await g.evaluate("document.documentElement.scrollWidth>innerWidth"));await g.close()
            if j=='calm':
                g=await page(720,800,reduced_motion='reduce');await g.click('#v-gallery');await g.click('#t-storm');await g.wait_for_timeout(500);await shot(g,'calm')
        print(' '.join(jobs),'errors',errs);await b.close()
asyncio.run(main())
