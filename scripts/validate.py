"""Browser smoke test for the default example. Requires Playwright and Edge."""
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="msedge", headless=True)
    for width, height in [(1280, 800), (390, 844)]:
        page = browser.new_page(viewport=dict(width=width, height=height), offline=True, has_touch=True)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto((Path(__file__).resolve().parents[1]/'examples/tree.html').as_uri())
        page.set_default_timeout(4000)
        page.wait_for_function('photos.length===4 && cfg.snow && time>0')
        page.mouse.click(10,height/2)
        page.wait_for_selector('#music[aria-pressed=true]')
        page.click('#pause')
        assert page.evaluate('paused')
        assert page.evaluate("player.state === 'running'")
        page.click('#music')
        page.wait_for_selector('#music[aria-pressed=false]')
        page.set_input_files('#files', dict(name='sample.png', mimeType='image/png',
                                           buffer=page.screenshot()))
        page.wait_for_function('batch===2 && photos.length===4 && photos[0].src.startsWith("blob:")')
        page.click('#edit')
        page.select_option('#theme','ice')
        page.fill('#heading','冬日')
        page.fill('#wishes','快乐')
        page.click('#settings button:last-child')
        assert page.title()=='冬日' and page.evaluate("pine===cfg.themes.ice[0]")
        for size in [(600,480),(width,height)]:
            page.set_viewport_size(dict(width=size[0],height=size[1]))
            page.wait_for_function('w===innerWidth && h===innerHeight && c.getTransform().e===canvas.width/2 && c.getTransform().f===canvas.height/2')
        page.mouse.move(width/2,height/2)
        page.mouse.wheel(0,-160)
        page.wait_for_function('zoom>1')
        page.mouse.click(width/2,height/2+page.evaluate('28*s*zoom'))
        assert page.is_visible('dialog img') and page.inner_text('dialog p')=='快乐'
        page.keyboard.press('Escape')
        page.mouse.dblclick(10, height/2)
        assert page.evaluate('zoom===1')
        session = page.context.new_cdp_session(page)
        for event, spread in [('touchStart', 30), ('touchMove', 60), ('touchEnd', 0)]:
            touches = [dict(x=width/2+i*spread, y=height/2) for i in (-1,1)] if spread else []
            session.send('Input.dispatchTouchEvent', dict(type=event, touchPoints=touches))
        page.wait_for_function('zoom>1.8 && fingers.size===0')
        page.mouse.dblclick(10, height/2)
        assert page.evaluate('zoom===1')
        before = page.evaluate('angle')
        page.mouse.move(width/2,height/2)
        page.mouse.down()
        page.mouse.move(width/2+70,height/2)
        page.mouse.up()
        assert page.evaluate('angle') != before
        x,y = page.evaluate('() => {const [x,y]=hits.at(-1);return [w/2+x*s,h/2+y*s]}')
        page.mouse.click(x,y)
        assert page.is_visible('dialog')
        page.keyboard.press('Escape')
        page.click('#gift')
        assert page.is_visible('dialog')
        page.keyboard.press('Escape')
        assert not errors, errors
        print(width, 'OK')
        page.close()
    browser.close()

