from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from os import environ
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
try:
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
        for width,height in [(1440,900),(390,844),(320,740)]:
            page=browser.new_page(viewport={'width':width,'height':height},reduced_motion='reduce')
            errors=[];page.on('pageerror',lambda ex: errors.append(str(ex)))
            response=page.goto(url);assert response.status==200
            assert page.locator('h1').count()==1 and page.locator('.project-card').count()==4
            photo=page.get_by_role('img',name='Shankar Bandi',exact=True)
            assert photo.count()==1 and photo.is_visible()
            assert photo.evaluate('(img) => img.complete && img.naturalWidth === 960 && img.naturalHeight === 1041 && Math.abs(img.width/img.height - 960/1041)<0.02')
            assert page.locator('#projects-title').inner_text() == 'Projects'
            assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), f'Horizontal overflow at {width}'
            page.get_by_role('link',name='Projects',exact=True).click();assert page.evaluate('location.hash')=='#projects'
            page.get_by_role('navigation').get_by_role('link',name='Contact',exact=True).click(); assert page.evaluate('location.hash')=='#contact'
            assert page.get_by_role('link',name='Email Shankar',exact=False).get_attribute('href').startswith('mailto:')
            assert not errors,errors
            print(f'PASS: {width}x{height} browser viewport, no overflow, four cards, navigation and contact link.')
            page.close()
        browser.close()
finally: server.shutdown()
