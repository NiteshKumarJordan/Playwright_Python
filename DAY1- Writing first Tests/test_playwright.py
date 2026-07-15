
from playwright.sync_api import Page, expect

def test_verify_PageURL(page: Page):
    page.goto("https://demowebshop.tricentis.com/")
    # Added the / at the end
    myurl = page.url
    print("url of the application:", myurl)
    expect(page).to_have_url("https://demowebshop.tricentis.com/")




def test_verify_PageTitle(page: Page):
    page.goto(" https://demowebshop.tricentis.com/")
    mytitle = page.title()
    print("title of the application:", mytitle)
    expect(page).to_have_title("Demo Web Shop")

