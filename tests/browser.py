"""Exercise the same controls and styles on the ASGI and Pyodide pages."""

import os
import re
import sys

from spaday_magicui.gallery import groups

from playwright.sync_api import expect, sync_playwright

url = sys.argv[1]
with sync_playwright() as playwright:
    browser = getattr(playwright, os.getenv("MAGICUI_BROWSER", "chromium")).launch()
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    try:
        page.get_by_role("heading", level=1).wait_for(timeout=150_000)
    except Exception:
        print(errors, page.locator("body").inner_text(), file=sys.stderr)
        raise
    gallery = "gallery" in url
    first, second = ("12.5", "24.5") if gallery else ("124", "728")
    ticker = page.locator("magic-number-ticker span")
    expect(ticker).to_have_text(first, timeout=12_000)
    button = page.get_by_role("button", name="Set reading to 24.5" if gallery else "Show week")
    arrow = button.locator("div.absolute")
    expect(arrow).to_have_css("opacity", "0")
    expect(button.locator(".bg-primary")).to_have_css("background-color", "rgb(36, 74, 57)")
    button.hover()
    expect(arrow).to_have_css("opacity", "1")
    expect(arrow).to_have_css("translate", "-20px")
    control = page.locator("magic-interactive-hover-button").first
    control.evaluate("el => { el.disabled = true; }")
    expect(button).to_be_disabled()
    button.evaluate("el => el.click()")
    expect(ticker).to_have_text(first)
    control.evaluate("el => { el.disabled = false; }")
    expect(button).to_be_enabled()
    button.press("Enter")
    expect(ticker).to_have_text(second, timeout=12_000)
    reset = page.get_by_role("button", name="Reset reading" if gallery else "Show today")
    reset.click()
    expect(ticker).to_have_text(first, timeout=12_000)

    host = page.locator("magic-animated-list")
    slots = host.locator("slot")
    expect(slots).to_have_count(3)
    # Magic UI renders the most recently revealed child first.
    order = """el => [...el.shadowRoot.querySelectorAll('slot')].map(s => s.assignedNodes()[0])"""
    matches = f"""el => ({order})(el).every((node, i) => node === [...el.children].reverse()[i])"""
    assert host.evaluate(matches)
    host.evaluate("el => el.append(el.firstElementChild)")
    page.wait_for_function(f"({matches})(document.querySelector('magic-animated-list'))")
    host.evaluate("el => el.append(document.createElement('article'))")
    expect(slots).to_have_count(4)
    assert host.evaluate(matches)
    host.evaluate("el => el.lastElementChild.remove()")
    expect(slots).to_have_count(3)
    assert host.evaluate(matches)
    if gallery:
        selector = page.get_by_role("combobox")
        seen = set()
        for group, names in groups.items():
            selector.select_option(group)
            for name in names.split():
                host = page.locator(f".preview > magic-{name}")
                expect(host).to_have_count(1)
                page.wait_for_function("(tag) => document.querySelector('.preview > '+tag)?.shadowRoot?.childElementCount > 0", arg=f"magic-{name}")
                seen.add(name)
            if group == "Components":
                for tag in ("magic-tweet-card", "magic-client-tweet-card"):
                    expect(page.locator(tag)).to_contain_text("shipment is ready for dispatch")
                expect(page.locator("magic-code-comparison code").first).to_contain_text("124")
                expect(page.locator("magic-file-tree")).to_contain_text("Albany.csv")
            if group == "Text":
                expect(page.locator("magic-highlighter .rough-annotation path").first).to_be_attached()
                gradient = page.locator("magic-animated-gradient-text span").first
                assert "gradient" in gradient.evaluate("el => getComputedStyle(el).backgroundImage")
            if group == "Effects":
                expect(page.locator("magic-animated-beam path").first).to_have_attribute("d", re.compile(r"M .+ Q .+"))
        assert len(seen) == 79
        # Bindings can deliver their first value after the custom element mounts.
        for name, config, selector in (
            ("avatar-circles", {"avatarUrls": [{"imageUrl": "data:,", "profileUrl": "#"}]}, "img"),
            ("kinetic-text", {"text": "Departing"}, ".sr-only"),
            ("morphing-text", {"texts": ["Albany", "Buffalo"]}, "svg"),
            ("word-rotate", {"words": ["Albany", "Buffalo"]}, "h1"),
        ):
            await_mount = """name => new Promise(resolve => {
                const host = document.createElement('magic-' + name);
                host.id = 'late-config';
                document.body.append(host);
                requestAnimationFrame(() => requestAnimationFrame(resolve));
            })"""
            page.evaluate(await_mount, name)
            late = page.locator("#late-config")
            late.evaluate("(host, config) => { host.config = config; }", config)
            expect(late.locator(selector).first).to_be_attached()
            late.evaluate("host => host.remove()")
    assert not errors, errors
    browser.close()
