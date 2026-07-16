from playwright.sync_api import Page, expect
import pytest


def test_multiSelect(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    multi_select = page.locator("#colors")
    expect(multi_select).to_be_visible()
    MS = multi_select.select_option(["Red", "Blue", "Green"])
    page.wait_for_timeout(7000)
    for data in MS:
        print(data)




