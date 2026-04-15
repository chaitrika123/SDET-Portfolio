from playwright.sync_api import Page, expect
from login_page import LoginPage # Bringing in our blueprint

def test_valid_user_login(page: Page):
    # 1. Setup: Go to the website
    page.goto("https://www.saucedemo.com/")
    
    # 2. Connect to our Page Object Model
    login_page = LoginPage(page)
    
    # 3. Action: Perform the login using our POM function
    login_page.do_login("standard_user", "secret_sauce")
    
    # 4. Assertions: Your two checks!
    # Check the URL redirection
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    
    # Check that the Products title is visible on the new page
    products_title = page.locator(".title")
    expect(products_title).to_be_visible()
import json
import pytest
from playwright.sync_api import Page, expect
from login_page import LoginPage 

# 1. Read the JSON data file
with open('test_data.json') as f:
    test_data = json.load(f)

# 2. Tell Pytest to loop through the data
@pytest.mark.parametrize("data", test_data)
def test_user_login(page: Page, data):
    # Print the scenario name to the terminal so we know which one is running
    print(f"\nRunning scenario: {data['scenario']}")
    
    page.goto("https://www.saucedemo.com/")
    login_page = LoginPage(page)
    
    # 3. Use the password from the JSON file!
    login_page.do_login("standard_user", data["password"])