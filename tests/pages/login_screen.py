"""
Login Screen Page Object Model for iOS
"""
from appium import webdriver
from typing import Optional
import time

from pages.base_page import BasePage
from config.app_config import AppConfig
from appium.webdriver.common.appiumby import AppiumBy


class LoginScreen(BasePage):
    """Page Object Model for Login Screen"""
    
    # Accessibility Identifiers (matching iOS app)
    LOGIN_TITLE = (AppiumBy.ACCESSIBILITY_ID, "login_title")
    USERNAME_FIELD = (AppiumBy.ACCESSIBILITY_ID, "username_field")
    PASSWORD_FIELD = (AppiumBy.ACCESSIBILITY_ID, "password_field")
    REMEMBER_ME_CHECKBOX = (AppiumBy.ACCESSIBILITY_ID, "remember_me_checkbox")
    REMEMBER_ME_LABEL = (AppiumBy.ACCESSIBILITY_ID, "remember_me_label")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "login_button")
    OFFLINE_INDICATOR = (AppiumBy.ACCESSIBILITY_ID, "offline_indicator")
    LOCKOUT_MESSAGE = (AppiumBy.ACCESSIBILITY_ID, "lockout_message")
    ERROR_MESSAGE = (AppiumBy.ACCESSIBILITY_ID, "error_message")
    FAILURE_COUNT = (AppiumBy.ACCESSIBILITY_ID, "failure_count")
    
    def __init__(self, driver: webdriver.Remote):
        super().__init__(driver)
        self._navigate_to_login_screen()
        self._verify_on_login_screen()
    
    def _navigate_to_login_screen(self):
        """Navigate to login screen if not already there"""
        time.sleep(2)  # Wait for app to load
        
        # Check if we're already on login screen
        if self.is_element_present(self.LOGIN_TITLE, timeout=5):
            return  # Already on login screen
        
        # Check if we're on success screen (user might be logged in with remember me)
        success_message_locator = (AppiumBy.ACCESSIBILITY_ID, "success_message")
        logout_button_locator = (AppiumBy.ACCESSIBILITY_ID, "logout_button")
        
        if self.is_element_present(success_message_locator, timeout=3):
            # We're on success screen, need to logout to get to login screen
            try:
                if self.is_element_present(logout_button_locator, timeout=2):
                    self.click_element(logout_button_locator)
                    time.sleep(2)  # Wait for navigation back to login
            except Exception as e:
                print(f"Warning: Could not logout from success screen: {e}")
        
        # Wait for login screen to appear
        max_attempts = 3
        for attempt in range(max_attempts):
            if self.is_element_present(self.LOGIN_TITLE, timeout=2):
                return
            time.sleep(0.5)
    
    def _verify_on_login_screen(self):
        """Verify that we are on the login screen"""
        assert self.is_element_present(self.LOGIN_TITLE, timeout=10), \
            "Not on login screen - login_title element not found"
    
    def enter_username(self, username: str):
        """Enter username in the username field"""
        self.send_keys_to_element(self.USERNAME_FIELD, username)
        return self
    
    def enter_password(self, password: str):
        """Enter password in the password field"""
        self.send_keys_to_element(self.PASSWORD_FIELD, password)
        return self
    
    def click_login_button(self):
        """Click the login button"""
        self.click_element(self.LOGIN_BUTTON)
        time.sleep(1)  # Wait for action to process
        return self
    
    def login(self, username: str, password: str):
        """Complete login flow"""
        self.enter_username(username)
        self.enter_password(password)
        time.sleep(0.5)  # Small delay before clicking
        self.click_login_button()
        return self

    def is_login_button_enabled(self) -> bool:
        """Check if login button is enabled"""
        try:
            button = self.find(self.LOGIN_BUTTON, timeout=5)
            return button.is_enabled()
        except Exception as e:
            print(f"Warning: Could not determine login button state: {e}")
            return False

    def is_login_button_present(self) -> bool:
        """Check if login button exists"""
        return self.is_element_present(self.LOGIN_BUTTON)
    
    def get_error_message(self) -> Optional[str]:
        """Get error message text if present"""
        if self.is_element_present(self.ERROR_MESSAGE):
            return self.get_element_text(self.ERROR_MESSAGE)
        return None
    
    def is_error_message_present(self) -> bool:
        """Check if error message is displayed"""
        return self.is_element_present(self.ERROR_MESSAGE)
    
    def get_lockout_message(self) -> Optional[str]:
        """Get lockout message text if present"""
        if self.is_element_present(self.LOCKOUT_MESSAGE):
            return self.get_element_text(self.LOCKOUT_MESSAGE)
        return None
    
    def is_locked_out(self) -> bool:
        """Check if account is locked out"""
        return self.is_element_present(self.LOCKOUT_MESSAGE)
    
    def is_offline_indicator_present(self) -> bool:
        """Check if offline indicator is displayed"""
        return self.is_element_present(self.OFFLINE_INDICATOR)
    
    def get_offline_message(self) -> Optional[str]:
        """Get offline message text"""
        if self.is_offline_indicator_present():
            return self.get_element_text(self.OFFLINE_INDICATOR)
        return None
    
    def check_remember_me(self):
        """Check the remember me checkbox"""
        try:
            checkbox = self.find(self.REMEMBER_ME_CHECKBOX, timeout=10)
            
            # Check current state
            current_checked = self.is_remember_me_checked()
            
            # If already checked, return early
            if current_checked:
                return self
            
            # Click the checkbox to toggle it
            checkbox.click()
            time.sleep(0.8)  # Wait for state to update
            
            # Verify it's now checked
            if not self.is_remember_me_checked():
                # If still not checked, try clicking again
                checkbox.click()
                time.sleep(0.8)
        except Exception as e:
            print(f"Warning: Could not check remember me checkbox: {e}")
        return self
    
    def uncheck_remember_me(self):
        """Uncheck the remember me checkbox"""
        try:
            checkbox = self.find(self.REMEMBER_ME_CHECKBOX)
            if self.is_remember_me_checked():
                checkbox.click()
                time.sleep(0.8)
        except:
            pass
        return self
    
    def is_remember_me_checked(self, timeout: int = 10) -> bool:
        """Check if the 'Remember Me' checkbox is checked"""
        try:
            checkbox = self.find(self.REMEMBER_ME_CHECKBOX, timeout=timeout)
            
            # iOS Toggle/Switch uses 'value' attribute: "1" for ON, "0" for OFF
            value = checkbox.get_attribute("value")
            if value == "1" or value == "true":
                return True
            
            # Alternative: check if selected
            if checkbox.is_selected():
                return True
            
            return False
        except Exception as e:
            print(f"Warning: Could not determine 'Remember Me' state: {e}")
            return False
    
    def get_failure_count_text(self) -> Optional[str]:
        """Get failure count text if present"""
        if self.is_element_present(self.FAILURE_COUNT):
            return self.get_element_text(self.FAILURE_COUNT)
        return None
    
    def wait_for_lockout_timer(self, timeout: int = 65):
        """Wait for lockout timer to expire"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            if not self.is_locked_out():
                return True
            time.sleep(1)
        return False
    
    def get_username_text(self) -> Optional[str]:
        """Get current username field value"""
        try:
            element = self.find(self.USERNAME_FIELD)
            return element.get_attribute("value") or element.text
        except Exception as e:
            print(f"Warning: Could not get username: {e}")
            return None

    def get_password_text(self) -> Optional[str]:
        """Get current password field value (may be masked)"""
        try:
            element = self.find(self.PASSWORD_FIELD)
            return element.get_attribute("value") or element.text
        except Exception as e:
            print(f"Warning: Could not get password: {e}")
            return None
