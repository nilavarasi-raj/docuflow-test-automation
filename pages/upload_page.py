from playwright.sync_api import Page


class UploadPage:
    def __init__(self, page: Page):
        self.page = page

        self.file_input = page.locator("#document")
        self.process_button = page.locator("#processButton")

    def upload_file(self, file_path):
        self.file_input.set_input_files(file_path)

    def process_document(self):
        self.process_button.click()
