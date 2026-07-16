from playwright.sync_api import Page, expect


def test_checkbox(page: Page):
    page.goto("https://testautomationpractice.blogspot.com/")
    checkbox = page.get_by_role("checkbox", name="Sunday", exact=True)

    expect(checkbox).to_be_visible()
    expect(checkbox).to_be_enabled()
    expect(checkbox).not_to_be_checked()

    checkbox.check()

    expect(checkbox).to_be_checked()
    expect(checkbox).to_have_value("sunday")
    page.wait_for_timeout(5000)

# count number of checkboxes
    days = ['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']
    checkboxes= []
    for day in days:
        checkbox = page.get_by_role("checkbox", name=day, exact=True)
        checkboxes.append(checkbox)

    print(f"Total checkboxes: {len(checkboxes)}")