from playwright.sync_api import Page, expect


def test_inputbox(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")



    input_box=page.locator("//input[@id='name']")
    expect(input_box).to_be_visible()
    expect(input_box).to_be_enabled()

    page.locator("//input[@id='name']").fill("NITESH TEST")
    page.locator("//input[@id='email']").fill("NITESH@test.com")
    page.locator("//input[@id='phone']").fill("8372845198")
    page.wait_for_timeout(5000)
