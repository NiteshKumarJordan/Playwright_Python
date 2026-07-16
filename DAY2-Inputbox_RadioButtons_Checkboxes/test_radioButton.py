from playwright.sync_api import Page, expect


def test_radioButton(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    radio_button =page.get_by_role("radio",name="Male", exact=True)
    expect(radio_button).to_be_visible()
    expect(radio_button).to_be_enabled()
    expect(radio_button).not_to_be_checked()
    expect(radio_button).to_have_value("male")

    radio_button.click()
    page.wait_for_timeout(5000)


    # check_box = page.locator("//input[@id='name']")
    # expect(input_box).to_be_visible()
    # expect(input_box).to_be_enabled()