# DocuFlow Test Automation
[![CI Status](https://github.com/nilavarasi-raj/docuflow-test-automation/actions/workflows/playwright-tests.yml/badge.svg?branch=main)](https://github.com/nilavarasi-raj/docuflow-test-automation/actions/workflows/playwright-tests.yml)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![Playwright](https://img.shields.io/badge/Playwright-1.65.2-green)
![Pytest](https://img.shields.io/badge/Pytest-9.2.0-blue)
![Tests](https://img.shields.io/badge/Tests-9%20Passed-brightgreen)
![Allure](https://img.shields.io/badge/Reporting-Allure-orange) 

A Python Playwright automation mini-project demonstrating UI automation,
Page Object Model (POM), functional testing, negative testing,
Boundary Value Analysis, regression testing, and automated test reporting.
 
## Project Overview
 
DocuFlow is a sample document-processing web application developed
for QA automation practice.
 
The project demonstrates how Python, Playwright, and Pytest can be used
to automate document-processing workflows.
 
### Application Features
 
- User login
- PDF, PNG, and JPG document uploads
- File size validation (maximum 10 MB)
- Unsupported file type validation
- Simulated document processing
- Mock invoice data extraction
- Processing result display
 
### Application Workflow
 
Login
→ Upload Document
→ Validate File
→ Process Document
→ Display Processing Result
 
**Note:** Document processing and extracted invoice data are simulated.
This project does not perform real OCR.
 
---
 
## Technology Stack
 
| Technology | Purpose |
|---|---|
| Python 3.13 | Programming language |
| Playwright for Python | UI automation |
| Pytest | Test execution framework |
| Page Object Model (POM) | Automation framework design |
| pytest-html | HTML test reports |
| Allure Report | Interactive test reporting |
| GitHub Actions | CI/CD automation |
| Git & GitHub | Version control |
| HTML, CSS, JavaScript | Sample web application |
 
---
 
## Project Structure
 
```text
docuflow-test-automation/
│
├── .github/
│   └── workflows/
│       └── playwright-tests.yml
│
├── app/
│   ├── index.html
│   ├── upload.html
│   └── result.html
│
├── pages/
│   ├── login_page.py
│   └── upload_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_document_flow.py
│   └── test_upload_validation.py
│
├── test_data/
│   └── sample-invoice.pdf
│
├── reports/
│   └── test_report.html
│
├── conftest.py
├── requirements.txt
├── .gitignore
└── README.md
```
 

The following directories are generated during development
or test execution and are excluded from version control:

- `.venv/` - Python virtual environment
- `__pycache__/` - Python bytecode cache
- `.pytest_cache/` - Pytest cache
- `reports/` - Generated Pytest HTML reports
- `allure-results/` - Allure raw test results
- `allure-report/` - Generated Allure HTML report

 
---
 
## Automated Test Scenarios
 
The framework currently contains 9 automated test scenarios.
 
### Login Testing
 
| Test Scenario | Expected Result |
|---|---|
| Valid login | Navigate to Upload Document page |
| Invalid login | Display invalid credentials message |
| Empty credentials | Display required-field validation message |
 
### Document Processing
 
| Test Scenario | Expected Result |
|---|---|
| Valid PDF upload and processing | Display processing result and mock invoice data |
 
### Upload Validation
 
| Test Scenario | Expected Result |
|---|---|
| No file selected | Display validation message |
| Unsupported TXT file | Reject unsupported file |
 
### Boundary Value Testing
 
The application supports a maximum upload size of 10 MB.
 
| File Size | Expected Result |
|---|---|
| 10 MB - 1 byte | Accepted |
| Exactly 10 MB | Accepted |
| 10 MB + 1 byte | Rejected |
 
Boundary Value Analysis verifies that the application
correctly handles values around the defined upload limit.
 
The file-size tests use synthetic file data to validate
upload-size restrictions.
 
---
 
## Test Execution Results
 
### Latest Local Regression Execution
 

| Metric | Result |
|---|---|
| Total Test Cases | 9 |
| Passed | 9 |
| Failed | 0 |
| Warnings | 0 |
| Pass Rate | 100% |
| Execution Time | 12.98 seconds |
| Browser | Chromium |
| Execution Mode | Headed |
| Python Version | 3.13.0 |
| Framework | Python Playwright + Pytest |

 
## Setup Instructions
 

### Prerequisites

Required:
- Python 3.13
- Git

Optional (for local Allure reporting):
- Node.js and npm
- Java 17
- Allure CLI

 
### 1. Clone the Repository
 
```bash
git clone https://github.com/nilavarasi-raj/docuflow-test-automation.git
cd docuflow-test-automation
```
 
Replace the placeholder with your actual GitHub repository URL.
 
### 2. Create a Virtual Environment
 
```powershell
python -m venv .venv
```
 
### 3. Install Dependencies
 
```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```
 
### 4. Install Playwright Chromium
 
```powershell
.\.venv\Scripts\python.exe -m playwright install chromium
```
 
### 5. Start DocuFlow Application
 
Open a terminal and run:
 
```powershell
.\.venv\Scripts\python.exe -m http.server 3000 --bind 127.0.0.1 --directory app
```
 
Application URL:
 
http://localhost:3000
 
Keep the application server running while executing tests.
 
### 6. Execute Automated Tests
 
Open another terminal:
 
```powershell
.\.venv\Scripts\python.exe -m pytest tests -v
```
 
### 7. Run Tests in Headed Mode
 
```powershell
.\.venv\Scripts\python.exe -m pytest tests -v --headed
```
 
Headed mode allows the user to observe browser automation.
 
---
 
## Page Object Model (POM)
 
The automation framework follows the Page Object Model design pattern.
 
### LoginPage
 
File: `pages/login_page.py`
 
Responsibilities:
 
- Open the login page
- Enter email
- Enter password
- Click Login
 
### UploadPage
 
File: `pages/upload_page.py`
 
Responsibilities:
 
- Select and upload documents
- Click Process Document
 
### Benefits of POM
 
- Reduces code duplication
- Improves maintainability
- Separates page interactions from test logic
- Supports reusable automation methods
 
---
 
## Test Reporting
 
The framework supports Pytest HTML and Allure reporting.
 
### Pytest HTML Report
 
Generate an HTML report:
 
```powershell
.\.venv\Scripts\python.exe -m pytest tests -v --html=reports/test_report.html --self-contained-html
```
 
Report location:
 
`reports/test_report.html`
 
The report provides:
 
- Test execution summary
- Passed and failed test results
- Execution duration
- Environment information
 
### Allure Report
 
Allure provides an interactive test execution dashboard.
 
Features include:
 
- Test execution summary
- Individual test results
- Execution duration
- Failure details
- Screenshot attachments
- Test suite navigation
 
### Generate Allure Results
 
```powershell
.\.venv\Scripts\python.exe -m pytest tests -v --alluredir=allure-results --clean-alluredir
```
 
### View Allure Dashboard
 
```powershell
allure.cmd serve allure-results
```
 
This generates and opens the Allure dashboard locally.
 
Allure CLI must be installed before running this command.
 
---
 
## Screenshots on Failure
 
The framework automatically captures browser screenshots
when Playwright tests fail during test execution.
 
Screenshot capture is implemented in:
 
`conftest.py`
 
### How It Works
 
1. Pytest executes the automated test.
2. The framework detects a test failure.
3. Playwright captures the browser screenshot.
4. The screenshot is attached to the Allure results.
5. The screenshot can be viewed in the Allure dashboard.
 
This functionality was verified using an intentionally
failing test scenario.
 
The temporary failure test was removed after verification.
 
---
 
## GitHub Actions CI/CD
 
The project includes a GitHub Actions workflow.
 
Workflow file:
 
`.github/workflows/playwright-tests.yml`
### CI/CD Execution Results

The automation suite was successfully executed using
GitHub Actions on an Ubuntu Linux runner.

| Metric | Result |
|---|---|
| Pipeline Status | Success |
| Total Test Cases | 9 |
| Passed | 9 |
| Failed | 0 |
| Warnings | 0 |
| Pass Rate | 100% |
| Test Execution Time | 7.95 seconds |
| Pipeline Duration | 47 seconds |
| Browser | Chromium |
| Execution Mode | Headless |
| Report Artifacts | Successfully generated |

[View Successful CI/CD Execution](https://github.com/nilavarasi-raj/docuflow-test-automation/actions/runs/48992239466)
 
### Workflow Triggers
 
The workflow is configured to execute on:
 
- Push
- Pull request
- Manual workflow execution
 
### CI/CD Workflow
 
1. Checkout GitHub repository
2. Set up Python 3.12
3. Install Python dependencies
4. Install Playwright Chromium
5. Start the DocuFlow application
6. Execute automated tests
7. Generate Allure test results
8. Generate Pytest HTML report
9. Upload test reports as GitHub Actions artifacts
 
### Test Reports
 
The workflow is configured to upload:
 
- Allure raw test results
- Pytest HTML report
 
These reports can be downloaded from the GitHub Actions
workflow run after execution.
 
**CI/CD Status:** Workflow configured locally.
GitHub Actions execution will be verified after the
repository is pushed to GitHub.
 
---
 
## Testing Techniques Demonstrated
 
- Functional Testing
- Positive Testing
- Negative Testing
- Boundary Value Analysis
- Regression Testing
- End-to-End UI Testing
- Test Data Validation
- Page Object Model
- Automated Test Reporting
- Screenshot Capture on Failure
 
---
 
## Defect Identification and Resolution
 
During automated testing, a validation defect was identified.
 
### Defect: Unsupported File Type Accepted
 
**Scenario:**
 
Upload an unsupported TXT file.
 
**Expected Result:**
 
Application should reject the file.
 
**Actual Result Before Fix:**
 
Application accepted the file and navigated to
the processing result page.
 
**Resolution:**
 
File extension validation was added to the
document upload functionality.
 
**Retesting Result:**
 
The unsupported file type test passed after the fix.
 
A full regression execution also passed.
 
---
 
## Project Limitations
 
- Document processing is simulated.
- Invoice extraction results use predefined mock data.
- Real OCR is not implemented.
- API automation is not currently implemented.
- File type validation is based on file extensions.
- The application is intended for QA automation practice.
 
---
 
## Future Enhancements
 
- API automation using Python
- Real OCR integration
- Additional negative test scenarios
- Enhanced test data management
- Allure execution history and trends
- Publish Allure reports using GitHub Pages
 
---
 
## Project Purpose
 
This project was developed as a hands-on QA automation
portfolio project to demonstrate practical experience in:
 
- Python automation
- Playwright
- Pytest
- Page Object Model
- Functional and negative testing
- Boundary Value Analysis
- Automated reporting
- CI/CD workflow configuration
 
The project focuses on building a maintainable
test automation framework for a simulated
document-processing application.