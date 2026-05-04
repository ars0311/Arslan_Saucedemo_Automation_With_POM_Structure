# 🚀 SauceDemo Website Automation - Selenium POM Project

## 📌 Project Overview
This project automates the testing of **SauceDemo** website using **Selenium WebDriver** with **Page Object Model (POM)** design pattern.

### ✅ Features Tested
- User Login (Valid/Invalid/Empty credentials)
- Add products to cart
- Remove products from cart
- Checkout process
- Fill shipping information
- Complete purchase
- User Logout

---

## 🛠️ Technologies Used

| Technology | Version |
|------------|---------|
| Python | 3.11+ |
| Selenium | 4.18.1 |
| pytest | 8.0.0 |
| webdriver-manager | 4.0.1 |
| pytest-html | For HTML reports |

---

## 📁 Project Structure

```

SauceDemo_automation/
│
├── pages/                      # Page Object Classes
│   ├── init.py
│   ├── login_page.py          # Login page locators & methods
│   ├── inventory_page.py      # Inventory/cart page methods
│   └── logout_page.py         # Logout functionality
│
├── tests/                      # Test Cases
│   ├── init.py
│   ├── test_login.py          # Login test scenarios
│   ├── test_inventory.py      # Cart & purchase tests
│   └── test_logout.py         # Logout test
│
├── conftest.py                 # pytest fixtures (driver, login)
├── requirements.txt            # Project dependencies
├── .gitignore                  # Git ignore rules
└── README.md                   # Project documentation

```

---

## 🔧 Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/login_automation.git
cd login_automation
```

2️⃣ Create Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

4️⃣ Run Tests

```bash
# Run all tests
pytest -v -s

# Run specific test file
pytest tests/test_login.py -v -s

# Run specific test case
pytest tests/test_login.py::TestLogin::test_valid_login -v -s
```

5️⃣ Generate HTML Report

```bash
# Basic HTML report
pytest --html=report.html

# Complete report with CSS (recommended)
pytest --html=report.html --self-contained-html -v -s

# Report with timestamp (Windows)
pytest --html=report_%date:~-4,4%%date:~-7,2%%date:~-10,2%.html --self-contained-html -v -s
```

---

🧪 Test Scenarios

Login Tests (test_login.py)

Test Case Description Expected Result
test_valid_login Valid username & password Login successful, redirect to inventory
test_invalid_username Wrong username Error message displayed
test_invalid_password Wrong password Error message displayed
test_empty_credentials Empty fields Error message displayed

Inventory Tests (test_inventory.py)

Test Case Description Expected Result
test_add_single_item Add 1 product to cart Cart count = 1
test_add_multiple_items Add 3 products to cart Cart count = 3
test_complete_purchase Complete checkout flow Purchase successful

Logout Tests (test_logout.py)

Test Case Description Expected Result
test_logout Click logout button Redirect to login page

---

🔑 Test Credentials

Username Password Purpose
standard_user secret_sauce Normal testing
locked_out_user secret_sauce Locked account test
problem_user secret_sauce Image loading issues

---

📊 Running HTML Report

After running tests with --html flag, open the generated report:

Windows:

```bash
start report.html
```

Mac:

```bash
open report.html
```

Linux:

```bash
xdg-open report.html
```

Sample Report Output

```
===========================================================
TEST REPORT
===========================================================
Total Tests: 8
Passed: 8 ✅
Failed: 0 ❌
Duration: 45.32 seconds

Results:
✅ test_valid_login - 3.21s
✅ test_invalid_username - 2.15s
✅ test_invalid_password - 2.08s
✅ test_add_to_cart - 4.12s
✅ test_checkout - 5.67s
✅ test_logout - 2.34s