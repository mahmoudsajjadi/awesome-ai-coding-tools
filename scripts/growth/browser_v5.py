"""Optional Playwright browser checks; pip install playwright; python -m playwright install chromium."""
import argparse, pathlib, tempfile
from v5_build import BASE

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--live',action='store_true');p.add_argument('--chromium',help='Optional installed Chromium executable');p.add_argument('--screenshots',type=pathlib.Path,help='Optional output directory');a=p.parse_args()
    from playwright.sync_api import sync_playwright
    base=BASE if a.live else 'http://127.0.0.1:8000/'
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=a.chromium) if a.chromium else pw.chromium.launch()
        ctx=browser.new_context(viewport={'width':1365,'height':900},accept_downloads=True);page=ctx.new_page();errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(base+'growth/v5/index.html',wait_until='domcontentloaded');page.locator('#csv').wait_for();page.wait_for_function('!document.querySelector("#csv").disabled');assert page.locator('#results-body tr').count()==4
        if a.screenshots:a.screenshots.mkdir(parents=True,exist_ok=True);page.screenshot(path=str(a.screenshots/'planner-desktop.png'),full_page=True)
        page.get_by_role('button',name='8 GiB',exact=True).click();assert page.locator('[name=memory]').input_value()=='8';assert '8 GiB' in page.locator('#planner-status').inner_text()
        page.locator('[name=context]').fill('16384');assert '8 GiB' in page.locator('#planner-status').inner_text()
        page.locator('[name=context]').fill('32769');assert page.locator('#csv').is_disabled();page.locator('[name=context]').fill('8192')
        with page.expect_download() as dl:page.locator('#csv').click()
        with tempfile.TemporaryDirectory() as tmp:
            f=pathlib.Path(tmp)/'estimates.csv';dl.value.save_as(f);assert 'Qwen2.5-Coder-7B-Instruct' in f.read_text(encoding='utf-8')
        page.goto(base+'growth/v5/index.html?memory=12&context=16384&bits=5');page.wait_for_function('!document.querySelector("#csv").disabled');assert page.locator('[name=memory]').input_value()=='12';assert page.locator('[name=context]').input_value()=='16384'
        target=page.locator('#results-body tr').nth(1).get_by_role('link',name='Details').get_attribute('href');assert 'params=7.61' in target
        page.locator('#results-body tr').nth(1).get_by_role('link',name='Details').click();page.wait_for_function('document.querySelector("#memory-form [name=params]").value === "7.61"');assert page.locator('#memory-form [name=context]').input_value()=='16384'
        # Test mobile at common viewport widths; scrollable tables are intentional.
        page.set_viewport_size({'width':390,'height':844});page.goto(base+'growth/v5/index.html');page.wait_for_function('!document.querySelector("#csv").disabled');assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        if a.screenshots:page.screenshot(path=str(a.screenshots/'planner-mobile.png'),full_page=True)
        nojs=browser.new_context(java_script_enabled=False);p2=nojs.new_page();p2.goto(base+'growth/v5/hardware-guide.html');assert p2.get_by_role('row').count()==5;nojs.close()
        assert not errors,errors
        browser.close();print('PASS: desktop/mobile planner, input validation, CSV download, URL restoration, advanced calculator deep link, static guide and page errors.')
if __name__=='__main__':main()
