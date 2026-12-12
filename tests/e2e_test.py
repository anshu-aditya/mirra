# End-to-end test of every Mirra feature (Playwright, headless Chromium).
# Run: cd app && python3 -m http.server 8765 &  then  python3 tests/e2e_test.py
# Needs: pip install playwright && playwright install chromium
import asyncio,json,base64
from playwright.async_api import async_playwright
U='http://localhost:8765/index.html'
R=[]
def ok(name,cond,info=''):R.append((name,bool(cond),str(info)));print(('PASS ' if cond else 'FAIL ')+name+(' — '+str(info) if info else ''),flush=True)
async def demo_until_saved(pg,limit=60):
  for i in range(limit):
    await pg.wait_for_timeout(300)
    m=await pg.inner_text('#msg')
    if m.startswith('Photo saved'):return True,m
  return False,m
async def go(pg,h):
  await pg.goto(U+'#home');await pg.goto(U+'#'+h);await pg.wait_for_timeout(250)
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(args=['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,accept_downloads=True,permissions=['camera'])
    pg=await ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    # HOME
    await go(pg,'home')
    ok('Home: clock shows time',':' in await pg.inner_text('#clock'),await pg.inner_text('#clock'))
    ok('Home: first visit greets without a name and asks for one',',' not in await pg.inner_text('#greet') and await pg.is_visible('#nameF'),await pg.inner_text('#greet'))
    await pg.fill('#nameIn','  Priya ');await pg.click('#nameF button.btn:not(.ghost)');await pg.wait_for_timeout(100)
    ok('Home: greeting uses the entered name',(await pg.inner_text('#greet')).endswith(', Priya') and not await pg.is_visible('#nameF'),await pg.inner_text('#greet'))
    await pg.reload();await pg.wait_for_timeout(300)
    ok('Home: name remembered on this device',(await pg.inner_text('#greet')).endswith(', Priya') and await pg.is_visible('#nameEdit'))
    await pg.click('#nameEdit');await pg.fill('#nameIn','Sam');await pg.click('#nameF button.btn:not(.ghost)');await pg.wait_for_timeout(100)
    ok('Home: "Change name" updates the greeting',(await pg.inner_text('#greet')).endswith(', Sam'))
    await pg.click('#nameEdit');await pg.fill('#nameIn','');await pg.click('#nameF button.btn:not(.ghost)');await pg.wait_for_timeout(100)
    ok('Home: clearing the name removes it',',' not in await pg.inner_text('#greet') and await pg.is_visible('#nameF'))
    ok('Home: no hard-coded name left',await pg.evaluate("!document.documentElement.outerHTML.includes('Anshu')"))
    ok('Home: 4 calendar events',await pg.locator('#events .ev').count()==4)
    ok('Home: 4-day forecast',await pg.locator('#fc > div').count()==4)
    ok('Home: deal tracker starts at 0','0 of 5' in await pg.inner_text('#dealTxt'))
    await pg.click('text=Start shoot');await pg.wait_for_timeout(300)
    ok('Home: Start shoot opens product step',await pg.is_visible('#sh-prod'))
    await go(pg,'home');await pg.click('text=Style me');await pg.wait_for_timeout(300)
    ok('Home: Style me opens stylist',await pg.is_visible('#v-stylist'))
    # NAV
    for h in ['home','shoot','stylist','gallery']:
      await pg.click(f'nav a[href="#{h}"]');await pg.wait_for_timeout(150)
      ok(f'Nav: {h} tab',await pg.is_visible(f'#v-{h}'))
    # SHOOT: every product, every pose, demo capture
    prods=['sneakers','hoodie','jacket','watch','shades'];total=0
    for pr in prods:
      await go(pg,'shoot');await pg.click(f'[data-p={pr}]')
      await pg.wait_for_timeout(600);ok(f'{pr}: search animation visible',await pg.is_visible('#sh-scan'))
      await pg.wait_for_timeout(3000)
      n=await pg.locator('#poses .pose').count();ok(f'{pr}: 5 poses listed',n==5,n)
      for i in range(5):
        if i: await pg.click('#backPoses');await pg.wait_for_timeout(300)
        await pg.click(f'.pose >> nth={i}');await pg.wait_for_timeout(200)
        name=await pg.inner_text('#liveH')
        saved,m=await demo_until_saved(pg)
        ok(f'{pr} / {name}: coached to match and auto-captured',saved,m+' '+(await pg.text_content('#scoreT')));total+=saved
    # full screen + split
    await go(pg,'shoot');await pg.click('[data-p=hoodie]');await pg.wait_for_timeout(3600);await pg.click('.pose >> nth=0');await pg.wait_for_timeout(300)
    await pg.click('#mFull');await pg.wait_for_timeout(500)
    ok('Full screen: reference overlay shown first',await pg.is_visible('#ovRef'))
    ok('Full screen: reference pane hidden',not await pg.is_visible('#cRef'))
    await pg.wait_for_timeout(2600);ok('Full screen: overlay hides, live view',not await pg.is_visible('#ovRef'))
    await pg.click('#mSplit');await pg.wait_for_timeout(400);ok('Split mode restores reference',await pg.is_visible('#cRef'))
    await pg.click('#restart');saved,m=await demo_until_saved(pg);ok('Try again re-runs coaching',saved,m)
    # step chip back to product
    await pg.click('#s1');await pg.wait_for_timeout(200);ok('Step chip "1 Product" goes back',await pg.is_visible('#sh-prod'))
    # camera mode (fake camera) + pose model
    await pg.click('[data-p=sneakers]');await pg.wait_for_timeout(3600);await pg.click('.pose >> nth=0');await pg.wait_for_timeout(300)
    await pg.click('#srcCam');await pg.wait_for_timeout(12000)
    note=await pg.inner_text('#srcNote');msg=await pg.inner_text('#msg')
    ok('Camera: stream starts and pose model loads','Tracking on' in note,note)
    ok('Camera: asks to step back when no body found','Step back' in msg or 'whole body' in msg,msg)
    # regression: camera must reconnect when switching poses (bug report, commit 000b73c)
    live=lambda: pg.evaluate("(()=>{const v=document.querySelector('#vid');const t=v.srcObject&&v.srcObject.getVideoTracks()[0];return !!(t&&t.readyState==='live')})()")
    ok('Camera: stream live before switching',await live())
    await pg.click('#backPoses');await pg.wait_for_timeout(300);await pg.click('.pose >> nth=2');await pg.wait_for_timeout(3000)
    ok('Regression: camera reconnects after "All poses" → new pose',await live() and await pg.inner_text('#liveTag')=='You · live',await pg.inner_text('#liveTag'))
    await pg.click('#s1');await pg.wait_for_timeout(200);await pg.click('[data-p=watch]');await pg.wait_for_timeout(3600);await pg.click('.pose >> nth=1');await pg.wait_for_timeout(3000)
    ok('Regression: camera reconnects after changing product',await live())
    await pg.click('nav a[href="#home"]');await pg.wait_for_timeout(300)
    ok('Camera: stream stops when leaving Shoot',not await live())
    await pg.click('nav a[href="#shoot"]');await pg.wait_for_timeout(200);await pg.click('[data-p=sneakers]');await pg.wait_for_timeout(3600);await pg.click('.pose >> nth=0');await pg.wait_for_timeout(3000)
    ok('Regression: camera reconnects after leaving and returning to Shoot',await live())
    # photo mode with an image without a person
    png=base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')
    open('/tmp/blank.png','wb').write(png)
    await pg.set_input_files('#photoIn','/tmp/blank.png');await pg.wait_for_timeout(4000)
    ok('Photo check: runs pose model on upload, handles no body','No full body' in await pg.inner_text('#msg'),await pg.inner_text('#msg'))
    await pg.click('#backPoses');await pg.wait_for_timeout(300);await pg.click('.pose >> nth=1');await pg.wait_for_timeout(800)
    ok('Photo mode falls back to demo person on a new pose',await pg.inner_text('#liveTag')=='Demo person')
    await pg.click('#srcDemo');await pg.wait_for_timeout(300);ok('Back to demo person',await pg.inner_text('#liveTag')=='Demo person')
    # GENERATOR: all products x vibes x levels, practise one
    gen=0
    for pr in prods:
      await go(pg,'shoot');await pg.click(f'[data-p={pr}]');await pg.wait_for_timeout(3600)
      ok(f'{pr}: brief prefilled',len(await pg.input_value('#brief'))>20)
      names=set()
      for v in ['Calm','Confident','Playful','Elegant']:
        for l in ['Beginner','Pro']:
          await pg.click(f'#vibe [data-v="{v}"]');await pg.click(f'#lvl [data-v="{l}"]');await pg.click('#genBtn');await pg.wait_for_timeout(120)
          nm=await pg.inner_text('#genName');why=await pg.locator('#genWhy li').count();names.add(nm);gen+=1
          if not nm or why<3: ok(f'{pr} generator {v}/{l}',False,nm)
      ok(f'{pr}: generator works for 4 vibes x 2 levels',True,f'{len(names)} distinct poses: '+', '.join(sorted(names)))
      await pg.click('#genAgain');await pg.wait_for_timeout(100);ok(f'{pr}: "Another idea" gives a pose',len(await pg.inner_text('#genName'))>3)
      await pg.click('#genGo');await pg.wait_for_timeout(200)
      saved,m=await demo_until_saved(pg);ok(f'{pr}: practise generated pose → auto-captured',saved,m)
    await go(pg,'shoot');await pg.click('[data-p=sneakers]');await pg.wait_for_timeout(3600)
    await pg.fill('#brief','Luxury sneaker, minimal and elegant. Show the sole.');await pg.click('#genBtn');await pg.wait_for_timeout(100)
    w=await pg.inner_text('#genWhy');ok('Generator reads brief: luxury + sole','luxury' in w and 'sole' in w,w.split('\n')[0])
    for bld in ['slim','athletic','curvy','broad']:
      await pg.select_option('#build',bld);await pg.select_option('#height','tall');await pg.click('#genBtn');await pg.wait_for_timeout(80)
    ok('Generator adapts to profile (tall)','tall frame' in await pg.inner_text('#genWhy'))
    # RECREATE a photo (screenshot upload and image link)
    import os
    fx=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fixtures','astronaut.jpg')
    await go(pg,'shoot');await pg.set_input_files('#rcFile',fx);await pg.wait_for_timeout(6000)
    ok('Recreate: screenshot upload finds the pose',await pg.inner_text('#rcName')=='Pose found',await pg.inner_text('#rcDesc'))
    ok('Recreate: notices legs are out of frame','upper body only' in await pg.inner_text('#rcVis'))
    look=await pg.inner_text('#rcLook');ok('Recreate: reads outfit colour and matches wardrobe','Top:' in look and '%' in look,look.replace('\n',' / ')[:90])
    await pg.click('#rcGo');await pg.wait_for_timeout(300)
    ok('Recreate: practise opens live view with photo reference',await pg.inner_text('#liveH')=='Recreated pose')
    saved,m=await demo_until_saved(pg);ok('Recreate: coached to match and auto-captured',saved,m)
    await pg.click('#backPoses');await pg.wait_for_timeout(5000);ok('Recreate: "All poses" returns to the recreate screen',await pg.is_visible('#sh-recreate'))
    await pg.click('#rcBack');await pg.fill('#rcLink','https://www.instagram.com/p/abc123/');await pg.click('#rcLinkF button');await pg.wait_for_timeout(300)
    ok('Recreate: Instagram link explains to use a screenshot','screenshot' in await pg.inner_text('#rcMsg'))
    async def img_route(route):await route.fulfill(path=fx,headers={'Access-Control-Allow-Origin':'*','Content-Type':'image/jpeg'})
    await pg.route('https://images.mirra-test.example/look.jpg',img_route)
    await pg.fill('#rcLink','https://images.mirra-test.example/look.jpg');await pg.click('#rcLinkF button');await pg.wait_for_timeout(6000)
    ok('Recreate: direct image link works',await pg.inner_text('#rcName')=='Pose found')
    # a real second server without CORS headers = a site that blocks apps from reading its images
    import subprocess,sys
    srv=subprocess.Popen([sys.executable,'-m','http.server','8767'],cwd=os.path.dirname(fx),stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);await pg.wait_for_timeout(1200)
    await pg.click('#rcBack');await pg.fill('#rcLink','http://localhost:8767/astronaut.jpg');await pg.click('#rcLinkF button');await pg.wait_for_timeout(2500)
    srv.terminate()
    ok('Recreate: blocked link gives a clear message',"Couldn't read" in await pg.inner_text('#rcMsg'))
    # STYLIST
    await go(pg,'stylist')
    for occ in ['shoot','casual','smart']:
      await pg.select_option('#occ',occ);await pg.click('#styleBtn');await pg.wait_for_timeout(200)
      ok(f'Stylist: outfit for {occ}',await pg.is_visible('#result') and await pg.locator('#why li').count()>=2,await pg.inner_text('#outH'))
    h1=await pg.inner_text('#why');await pg.click('#another');await pg.wait_for_timeout(200)
    ok('Stylist: "Another option" changes title','option 2' in await pg.inner_text('#outH'))
    ok('Stylist: grooming checklist 4 items',await pg.locator('#groom input').count()==4)
    await pg.check('#g0');ok('Stylist: checklist tickable',await pg.is_checked('#g0'))
    n0=await pg.locator('#wgrid .item').count()
    await pg.fill('#aName','Test linen shirt');await pg.select_option('#aType','top');await pg.click('#addBtn');await pg.wait_for_timeout(200)
    ok('Wardrobe: add item',await pg.locator('#wgrid .item').count()==n0+1,f'{n0}→{n0+1}')
    # colour: swatch, name detection, custom picker, edit existing item (bug: colour could not be changed)
    col=lambda name: pg.evaluate(f"JSON.parse(localStorage.getItem('mirra_ward')).find(w=>w.n===`{name}`)?.c")
    await pg.fill('#aName','Test scarf');await pg.select_option('#aType','acc');await pg.click('#sws [aria-label="red"]');await pg.click('#addBtn');await pg.wait_for_timeout(150)
    ok('Wardrobe: colour swatch is saved',await col('Test scarf')=='#c8432e',await col('Test scarf'))
    await pg.fill('#aName','');await pg.type('#aName','Navy blazer');await pg.select_option('#aType','outer');await pg.wait_for_timeout(50)
    ok('Wardrobe: colour word in the name picks the colour',await pg.inner_text('#aColName')=='navy',await pg.inner_text('#aColName'))
    await pg.click('#addBtn');await pg.wait_for_timeout(150);ok('Wardrobe: name-detected colour saved',await col('Navy blazer')=='#2a3550')
    await pg.fill('#aName','Test belt');await pg.evaluate("(()=>{const i=document.querySelector('#aCol');i.value='#123456';i.dispatchEvent(new Event('input',{bubbles:true}))})()")
    await pg.click('#addBtn');await pg.wait_for_timeout(150);ok('Wardrobe: custom colour picker saved',await col('Test belt')=='#123456')
    ok('Wardrobe: type label reads "Accessory"','Accessorie\n' not in (await pg.inner_text('#wgrid'))+'\n' and 'Accessory' in await pg.inner_text('#wgrid'))
    await pg.click('[aria-label="Edit Test scarf"]');await pg.wait_for_timeout(150)
    ok('Wardrobe: tapping an item opens edit',await pg.inner_text('#addH')=='Edit item' and await pg.input_value('#aName')=='Test scarf')
    await pg.click('#sws [aria-label="yellow"]');await pg.fill('#aName','Test scarf yellow');await pg.click('#addBtn');await pg.wait_for_timeout(150)
    ok('Wardrobe: edit changes colour and name',await col('Test scarf yellow')=='#e8c84a' and await col('Test scarf') is None)
    n1=await pg.evaluate("JSON.parse(localStorage.getItem('mirra_ward')).length")
    ok('Wardrobe: edit does not add a duplicate',n1==n0+4,f'{n0}+4 → {n1}')
    for nm in ['Test scarf yellow','Navy blazer','Test belt']:
      await pg.click(f'[aria-label="Remove {nm}"]');await pg.wait_for_timeout(80)
    await pg.click('#wFilt [data-f=shoes]');await pg.wait_for_timeout(100);ok('Wardrobe: filter Shoes',await pg.locator('#wgrid .item').count()==3)
    await pg.click('#wFilt [data-f=all]');await pg.wait_for_timeout(100)
    await pg.reload();await pg.wait_for_timeout(400);ok('Wardrobe: added item persists after reload','Test linen shirt' in await pg.inner_text('#wgrid'))
    await pg.click('[aria-label="Remove Test linen shirt"]');await pg.wait_for_timeout(100);ok('Wardrobe: delete item','Test linen shirt' not in await pg.inner_text('#wgrid'))
    # GALLERY
    await go(pg,'gallery');n=await pg.locator('#gal figure').count();ok('Shots: gallery keeps last 8',n==8,n)
    async with pg.expect_download() as d: await pg.click('[data-save="0"]')
    f=(await d.value).suggested_filename;ok('Shots: Save gives named JPEG',f.startswith('Mirra_') and f.endswith('.jpg'),f)
    cnt=0
    async def ondl(dl):
      nonlocal cnt;cnt+=1
    pg.on('download',ondl);await pg.click('#saveAll');await pg.wait_for_timeout(4500)
    ok('Shots: Save all exports every shot',cnt==n,f'{cnt} files')
    await pg.click('[data-delshot="0"]');await pg.wait_for_timeout(200);ok('Shots: delete',await pg.locator('#gal figure').count()==n-1)
    await pg.reload();await pg.wait_for_timeout(400);ok('Shots: persist after reload',await pg.locator('#gal figure').count()==n-1)
    await go(pg,'home');ok('Home: deal tracker counts sneaker shots','of 5' in await pg.inner_text('#dealTxt') and not (await pg.inner_text('#dealTxt')).startswith('0'),await pg.inner_text('#dealTxt'))
    # PHOTO EDITOR
    await go(pg,'gallery');first=await pg.get_attribute('#gal img[data-gi="0"]','src')
    await pg.click('[data-editshot="0"]');await pg.wait_for_timeout(800)
    ok('Editor: opens with preview',await pg.is_visible('#ed') and await pg.evaluate("document.querySelector('#cEd').width>0"))
    ok('Editor: 9 filter presets with previews',await pg.locator('#presets button').count()==9)
    ok('Editor: 6 adjustment sliders',await pg.locator('#sliders input[type=range]').count()==6)
    await pg.click('[data-editshot="0"]') if not await pg.is_visible('#ed') else None
    await pg.click('#presets [data-p="B&W"]');await pg.wait_for_timeout(300)
    gray=await pg.evaluate("(()=>{const c=document.querySelector('#cEd');const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let m=0;for(let i=0;i<d.length;i+=400)m=Math.max(m,Math.abs(d[i]-d[i+1]),Math.abs(d[i+1]-d[i+2]));return m})()")
    ok('Editor: B&W preview is grey',gray<=3,f'max channel diff {gray}')
    ok('Editor: preset moves sliders',await pg.input_value('#fx_s')=='-100')
    await pg.click('#edCmp');await pg.wait_for_timeout(200)
    col=await pg.evaluate("(()=>{const c=document.querySelector('#cEd');const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;let m=0;for(let i=0;i<d.length;i+=400)m=Math.max(m,Math.abs(d[i]-d[i+2]));return m})()")
    ok('Editor: Before shows the original',col>10,f'colour diff {col}');await pg.click('#edCmp')
    await pg.evaluate("(()=>{const i=document.querySelector('#fx_b');i.value=20;i.dispatchEvent(new Event('input',{bubbles:true}))})()");await pg.wait_for_timeout(200)
    ok('Editor: slider makes a custom edit',await pg.inner_text('#fo_b')=='20' and not await pg.evaluate("document.querySelector('#presets button.on')"))
    await pg.click('#edClose');await pg.wait_for_timeout(200)
    ok('Editor: Cancel keeps the photo unchanged','edited' not in await pg.inner_text('#gal figure >> nth=0') and await pg.get_attribute('#gal img[data-gi="0"]','src')==first)
    await pg.click('[data-editshot="0"]');await pg.wait_for_timeout(800);await pg.click('#presets [data-p="B&W"]');await pg.click('#edSave');await pg.wait_for_timeout(1200)
    ok('Editor: saved edit shows in gallery','B&W' in await pg.inner_text('#gal figure >> nth=0') and await pg.get_attribute('#gal img[data-gi="0"]','src')!=first)
    async with pg.expect_download() as d: await pg.click('[data-save="0"]')
    fpath=await (await d.value).path()
    from PIL import Image
    im=Image.open(fpath).convert('RGB');px=list(im.resize((40,40)).getdata());diff=max(max(abs(r-g),abs(g-b)) for r,g,b in px)
    ok('Editor: saved/exported file has the filter applied',diff<=4,f'{im.size[0]}x{im.size[1]}, max channel diff {diff}')
    await pg.reload();await pg.wait_for_timeout(1200)
    ok('Editor: edit persists after reload','B&W' in await pg.inner_text('#gal figure >> nth=0'))
    await pg.click('[data-editshot="0"]');await pg.wait_for_timeout(800);await pg.click('#edReset');await pg.click('#edSave');await pg.wait_for_timeout(500)
    ok('Editor: Reset returns to the original','B&W' not in await pg.inner_text('#gal figure >> nth=0') and await pg.get_attribute('#gal img[data-gi="0"]','src')==first)
    await pg.click('[data-editshot="0"]');await pg.wait_for_timeout(500);await pg.evaluate("location.hash='#home'");await pg.wait_for_timeout(300)
    ok('Editor: closes when leaving Shots',not await pg.is_visible('#ed'))
    # regression: deleting the last photo must stay deleted after refresh (bug report, commit 000b73c)
    await go(pg,'gallery')
    while await pg.locator('[data-delshot="0"]').count():
      await pg.click('[data-delshot="0"]');await pg.wait_for_timeout(100)
    ok('Shots: all photos deleted',await pg.locator('#gal figure').count()==0)
    await pg.reload();await pg.wait_for_timeout(400)
    ok('Regression: deleted photos stay deleted after refresh',await pg.locator('#gal figure').count()==0)
    ok('Regression: photo storage cleared',await pg.evaluate("localStorage.getItem('mirra_shots')") in (None,'[]'))
    # desktop size
    pg2=await ctx.new_page();await pg2.set_viewport_size({'width':1280,'height':800});await pg2.goto(U+'#stylist');await pg2.wait_for_timeout(400)
    ok('Desktop layout: no horizontal overflow',await pg2.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
    ok('Phone layout: no horizontal overflow',await pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1'))
    ok('No JavaScript errors',not errs,errs[:3])
    await b.close()
  json.dump(R,open('test_results.json','w'))
  print('\nTOTAL',sum(r[1] for r in R),'/',len(R))
asyncio.run(main())
