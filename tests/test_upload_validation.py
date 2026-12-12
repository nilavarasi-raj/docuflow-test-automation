from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.upload_page import UploadPage

def test_no_file_selected(page: Page):
    # Login using POM
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        "tester@docuflow.com",
        "Test@123"
    )

    # Verify Upload page
    expect(
        page.get_by_role("heading", name="Upload Document")
    ).to_be_visible()

    # Initialize UploadPage
    upload_page = UploadPage(page)

    # Process without selecting a file
    upload_page.process_document()

    # Verify validation message
    expect(
        page.get_by_text("Please select a document")
    ).to_be_visible()


import pytest
@pytest.mark.parametrize(
    "file_size, should_accept",
    [
        (10 * 1024 * 1024 - 1, True),
        (10 * 1024 * 1024, True),
        (10 * 1024 * 1024 + 1, False),
    ]
)
def test_upload_file_size_boundary(
    page: Page,
    file_size,
    should_accept
):

    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        "tester@docuflow.com",
        "Test@123"
    )

    # Generate a test PDF-sized file in memory
    test_file = {
        "name": "boundary-test.pdf",
        "mimeType": "application/pdf",
        "buffer": b"%PDF-1.4\n" + b"0" * (file_size - 9)
    }

    # Upload document
    upload_page = UploadPage(page)
    upload_page.upload_file(test_file)

    # Process document
    upload_page.process_document()

    if should_accept:
        expect(
            page.get_by_role("heading", name="Processing Result")
        ).to_be_visible()
    else:
        expect(
            page.get_by_text("File size must not exceed 10 MB")
        ).to_be_visible()

def test_unsupported_file_type(page: Page):
    # Login using POM
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(
        "tester@docuflow.com",
        "Test@123"
    )

    # Initialize UploadPage
    upload_page = UploadPage(page)

    # Upload unsupported TXT file
    test_file = {
        "name": "invalid.txt",
        "mimeType": "text/plain",
        "buffer": b"This is a test file"
    }
    upload_page.upload_file(test_file)

    # Process document
    upload_page.process_document()

    # Verify validation message
    expect(
        page.get_by_text("Unsupported file type")
    ).to_be_visible()
