import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        # Load the local index.html file
        import os
        path = "file://" + os.path.abspath("index.html")
        await page.goto(path)

        # Mobile
        await page.set_viewport_size({"width": 375, "height": 812})
        await page.screenshot(path="mobile.png")

        # Tablet
        await page.set_viewport_size({"width": 768, "height": 1024})
        await page.screenshot(path="tablet.png")

        # Desktop
        await page.set_viewport_size({"width": 1440, "height": 900})
        await page.screenshot(path="desktop.png")

        await browser.close()

asyncio.run(run())
