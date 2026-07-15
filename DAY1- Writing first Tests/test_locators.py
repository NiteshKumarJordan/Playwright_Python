from playwright.sync_api import Page, expect
import re




def test_locators(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.wait_for_timeout(5000)

    # 1) page.get_by_alt_text()

    #logo = page.get_by_alt_text("Tricentis Demo Web Shop")

    # 2) page.get_by_text()

    #text = page.get_by_text("Welcome to our store")
    # by regular expression
    #expect(page.get_by_text(re.compile(".*Featured.*"))).to_be_visible()
    #expect(text).to_be_visible()


    #3) page.getByRole
    #expect(page.get_by_role("button", name="Vote")).to_be_visible()

    # page_get_by_label
    page.goto("https://demowebshop.tricentis.com/register")
    page.get_by_label("First name:").fill("NITESH")
    page.wait_for_timeout(5000)






