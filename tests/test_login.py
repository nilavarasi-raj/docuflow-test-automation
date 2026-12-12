from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_valid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("tester@docuflow.com", "Test@123")

    expect(page.get_by_role("heading", name="Upload Document")).to_be_visible()
    expect(page).to_have_url("http://localhost:3000/upload.html")

def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("tester@docuflow.com", "WrongPassword")
    expect(page.get_by_text("Invalid email or password")).to_be_visible()

def test_empty_credentials(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("", "")
    expect(page.get_by_text("Email and password are required")).to_be_visible()
