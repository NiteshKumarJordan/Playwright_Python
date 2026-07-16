from playwright.sync_api import Page, expect
import pytest

def test_singleSelect(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

# 3 ways to select dropdown in playwright
  #1. By LABEL
    # page.locator("#country").select_option("India")
    # page.wait_for_timeout(5000)
  #2. Value- Attributes
    # page.locator("#country").select_option("germany")
    # page.wait_for_timeout(5000)

  #3.By Index
    page.locator("#country").select_option(index=3)
    page.wait_for_timeout(5000)