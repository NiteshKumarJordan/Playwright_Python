from textwrap import fill

import pytest
from playwright.sync_api import Page, expect

def test_use_css(page: Page):
    page.goto("https://demowebshop.tricentis.com")

    #tag-id
    # page.locator("input#small-searchterms").fill("TSHIRTS")
    # page.wait_for_timeout(5000)

    # tag-attribute
    page.locator("input[name=q]").fill("TSHIRTS-NITESH")


