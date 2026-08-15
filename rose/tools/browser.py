"""Playwright-based browser automation tools for ROSE's Computer agent."""

from langchain_core.tools import tool
from typing import Optional


@tool
def browse_website(url: str, wait_seconds: int = 2) -> dict:
    """Open a URL in a headless browser and return the rendered page text.

    Uses Playwright to render JavaScript-heavy pages that plain HTTP fetches
    cannot handle correctly.
    """
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=30000)
            page.wait_for_timeout(wait_seconds * 1000)
            title = page.title()
            content = page.inner_text("body")[:8000]
            browser.close()
            return {"url": url, "title": title, "content": content}
    except Exception as e:
        return {"url": url, "error": str(e)}


@tool
def click_element(url: str, selector: str) -> dict:
    """Navigate to a URL and click an element identified by a CSS selector."""
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=30000)
            page.click(selector, timeout=10000)
            page.wait_for_timeout(1000)
            content = page.inner_text("body")[:4000]
            browser.close()
            return {"url": url, "selector": selector, "content": content, "success": True}
    except Exception as e:
        return {"url": url, "selector": selector, "error": str(e), "success": False}


@tool
def fill_form(url: str, fields: dict, submit_selector: Optional[str] = None) -> dict:
    """Fill form fields on a page identified by CSS selector -> value, optionally submitting.

    This is a HIGH risk action (submits data to a third party) and requires
    explicit user approval before being invoked by an agent.
    """
    try:
        from playwright.sync_api import sync_playwright

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto(url, timeout=30000)
            for selector, value in fields.items():
                page.fill(selector, value)
            if submit_selector:
                page.click(submit_selector)
                page.wait_for_timeout(1500)
            content = page.inner_text("body")[:4000]
            browser.close()
            return {"url": url, "content": content, "success": True}
    except Exception as e:
        return {"url": url, "error": str(e), "success": False}
