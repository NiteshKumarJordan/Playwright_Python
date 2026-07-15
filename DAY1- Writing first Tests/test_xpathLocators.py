from playwright.sync_api import Page,expect
def test_xpathLocator(page:Page):
    page.goto("https://demowebshop.tricentis.com")
    logo = page.locator("//img[@alt='Tricentis Demo Web Shop']")
    expect(logo).to_be_visible()

    products= page.locator("//h2//a[contains(@href,'computer')]")
    products_count = products.count()
    print(products_count)

    print(products.all_text_contents())
    page.wait_for_timeout(5000)


