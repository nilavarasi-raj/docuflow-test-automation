from pathlib import Path
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.upload_page import UploadPage

def test_document_upload_and_processing(page: Page):

    #Login using POM
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        "tester@docuflow.com",
        "Test@123"
    )

    #Verify Upload page
    expect(
        page.get_by_role("heading", name="Upload Document")
    ).to_be_visible()

    #Initialize UploadPage
    upload_page = UploadPage(page)

    #Get PDF file path
    pdf_path = (
        Path(__file__).resolve().parent.parent
        / "test_data"
        / "sample-invoice.pdf"
    )

    #Upload PDF using POM
    upload_page.upload_file(str(pdf_path))

    #Process document using POM
    upload_page.process_document()

    #Verify Result page
    expect(
        page.get_by_role("heading", name="Processing Result")
    ).to_be_visible()

    #Verify mock extracted data
    expect(page.get_by_text("INV-1001")).to_be_visible()
    expect(page.get_by_text("ABC Limited")).to_be_visible()
    expect(page.get_by_text("£1,250")).to_be_visible()
    expect(page.get_by_text("Status: Processed")).to_be_visible()
