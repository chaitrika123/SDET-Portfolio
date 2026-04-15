class LoginPage:
    def __init__(self, page):
        self.page = page
        
        # 1. The Locators (Our Blueprint Addresses)
        self.username_field = page.locator("#user-name")
        self.password_field = page.locator("#password")
        self.submit_button = page.locator("#login-button")
    def do_login(self, username_text, password_text):
        # 1. Type the username
        self.username_field.fill(username_text)
        
        # 2. Type the password
        self.password_field.fill(password_text)
        
        # 3. Click the button
        self.submit_button.click()
        