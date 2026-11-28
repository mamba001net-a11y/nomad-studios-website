"""Browser acceptance checks. Run: python qa.py [base-url] [output-directory]."""
import json,sys,time
from pathlib import Path
from playwright.sync_api import sync_playwright
base=(sys.argv[1] if len(sys.argv)>1 else 'http://localhost:4173/').rstrip('/')+'/'
out=Path(sys.argv[2] if len(sys.argv)>2 else 'test-results');out.mkdir(parents=True,exist_ok=True)
results=[];errors=[];bad=[]
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(reduced_motion='reduce')
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('response',lambda r:bad.append([r.status,r.url]) if r.status>=400 and r.url.startswith(base) else None)
    for width,height in [(360,800),(390,844),(768,1024),(1920,1080),(2560,1440),(3840,2160)]:
        page.set_viewport_size({'width':width,'height':height});page.goto(base);page.evaluate('document.fonts.ready')
        for lang in ['ru','en']:
            if page.locator('html').get_attribute('lang')!=lang:page.locator('.language').click()
            assert page.locator('html').get_attribute('lang')==lang
            overflow=page.evaluate('document.documentElement.scrollWidth>innerWidth')
            assert not overflow,f'Horizontal overflow {width} {lang}'
            assert page.locator('.project-card').count()==5
            assert page.locator('#news').count()==0
            if width<=860:
                page.locator('.menu').click();assert page.locator('.nav').is_visible()
                page.locator('.nav a[href="./#projects"]').click()
                assert page.locator('.menu').get_attribute('aria-expanded')=='false'
            else:
                page.locator('.nav a[href="./#projects"]').click()
            assert page.evaluate('location.hash')=='#projects'
            page.reload();assert page.locator('html').get_attribute('lang')==lang
            results.append({'viewport':f'{width}x{height}','language':lang,'overflow':False,'navigation':True,'language_persistence':True})
        if width in [390,1920]:
            page.locator('.language').click();page.goto(base);page.evaluate('document.fonts.ready')
            page.screenshot(path=str(out/('mobile.png' if width==390 else 'desktop.png')),full_page=True)
    page.set_viewport_size({'width':390,'height':844})
    for project in json.loads(Path('data/projects.json').read_text(encoding='utf8')):
        response=page.goto(base+project['id']+'.html');assert response.status==200
        if page.locator('html').get_attribute('lang')!='ru':page.locator('.language').click()
        assert page.locator('h1').inner_text()==project['name']
        assert not page.evaluate('document.documentElement.scrollWidth>innerWidth')
        assert page.locator('img').evaluate('(img)=>img.complete&&img.naturalWidth>0')
        page.locator('.language').click();page.reload()
        assert page.locator('html').get_attribute('lang')=='en'
        page.locator('.language').click()
        results.append({'project':project['id'],'page':True,'mobile_overflow':False,'languages':True})
    page.goto(base);page.keyboard.press('Tab');assert page.locator('.skip-link').evaluate('(e)=>e===document.activeElement')
    page.keyboard.press('Enter');assert page.evaluate('location.hash')=='#main'
    links=page.locator('a').evaluate_all('(a)=>a.map(e=>e.getAttribute("href"))')
    for link in set(links):
        if link.startswith('http'):
            assert link in ['https://www.youtube.com/@Blleeaak','https://t.me/NOMAD1STUDIOS','https://t.me/NOMADstudios_bot']
        elif '#' in link:
            anchor=link.split('#')[-1];assert page.locator('#'+anchor).count()==1
        else:assert page.request.get(base+link).status==200
    assert page.locator('.core').evaluate('(e)=>getComputedStyle(e).animationName')=='none'
    page.emulate_media(reduced_motion='no-preference');page.reload()
    assert page.locator('.core').evaluate('(e)=>getComputedStyle(e).animationName')=='float'
    page.locator('#community').scroll_into_view_if_needed();page.locator('.community-heading').wait_for(state='visible')
    page.set_viewport_size({'width':1920,'height':1080});page.goto(base+'nomad-vr.html');page.emulate_media(reduced_motion='reduce');page.screenshot(path=str(out/'nomad-vr.png'),full_page=True)
    # Every local image and self-hosted font must load.
    for asset in ['assets/manrope.woff2','assets/unbounded.woff2','assets/social-cover.png','assets/favicon.svg','robots.txt','sitemap.xml']:
        assert page.request.get(base+asset).status==200,asset
    browser.close()
assert not errors,errors
assert not bad,bad
report={'base_url':base,'checks':results,'javascript_errors':errors,'http_errors':bad,'keyboard_skip_link':True,'reduced_motion':True,'social_destinations':'Match all three supplied URLs; external platform availability not asserted','animation_enabled':True,'local_links':True}
(out/'browser-tests.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps({'passed':len(results),'javascript_errors':errors,'http_errors':bad,'output':str(out)},ensure_ascii=False))
