import playwright

browser = await playwright.chromium.launch()
context = await browser.new_context(record_video_dir="videos/")
page = await context.new_page()
await page.goto("https://example.com")
await context.close()  # video is saved automatically