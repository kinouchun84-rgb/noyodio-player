from pathlib import Path
from playwright.sync_api import sync_playwright
import subprocess, tempfile, shutil
with tempfile.TemporaryDirectory() as folder, sync_playwright() as p:
    a,b=[Path(folder)/f'{n}.mp4' for n in [2,10]]
    subprocess.run(['ffmpeg','-loglevel','error','-f','lavfi','-i','color=c=blue:s=180x320:d=8','-c:v','libx264',str(a)],check=True)
    shutil.copy(a,b)
    browser=p.chromium.launch(channel='chromium')
    for w,h in [(360,740),(1280,800)]:
        page=browser.new_page(viewport={'width':w,'height':h})
        page.set_default_timeout(4000)
        page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        page.set_input_files('#files',[b,a])
        page.wait_for_function('video.readyState>=2')
        assert page.inner_text('#title')=='2.mp4'
        page.click('#speed')
        assert page.evaluate('video.playbackRate')==1.25
        page.evaluate('video.pause();video.currentTime=3')
        page.wait_for_function('!video.seeking')
        page.click('#next')
        page.wait_for_function('video.readyState>=2')
        assert page.inner_text('#title')=='10.mp4'
        page.click('#prev')
        page.wait_for_function('video.currentTime>=3 && video.currentTime<4')
        page.evaluate('video.currentTime=7.8; video.play()')
        page.wait_for_function('current===1')
        page.click('#clear')
        assert page.is_visible('#intro')
        print(w,'passed')
        page.close()
    browser.close()
