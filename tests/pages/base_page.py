from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from appium.webdriver.common.appiumby import AppiumBy
from typing import Optional
import time


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.timeout = timeout

    # ---------- Core find methods ----------

    def find(self, locator, timeout=None):
        """Find a single element by locator"""
        wait_time = timeout or self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_element_located(locator)
        )

    def finds(self, locator, timeout=None):
        """Find multiple elements by locator"""
        wait_time = timeout or self.timeout
        return WebDriverWait(self.driver, wait_time).until(
            EC.presence_of_all_elements_located(locator)
        )

    # ---------- Actions ----------

    def click_element(self, locator):
        """Click an element"""
        element = self.find(locator)
        element.click()
        time.sleep(0.5)  # Small delay after click
        return element

    def send_keys_to_element(self, locator, text, clear_first=True):
        """Send keys to an element"""
        element = self.find(locator)
        
        if clear_first:
            try:
                element.clear()
                time.sleep(0.3)
            except:
                # Fallback: select all and delete
                try:
                    element.click()
                    time.sleep(0.3)
                    element.send_keys("\b" * 50)  # Backspace multiple times
                    time.sleep(0.3)
                except:
                    pass
        
        element.send_keys(text)
        time.sleep(0.5)
        return element

    def get_element_text(self, locator) -> Optional[str]:
        """Get text from element"""
        try:
            element = self.find(locator)
            text = element.text
            # If text is empty, try get_attribute
            if not text:
                text = element.get_attribute("value") or element.get_attribute("label")
            return text if text else None
        except:
            return None

    # ---------- State checks ----------

    def is_element_present(self, locator, timeout=5) -> bool:
        """Check if element is present"""
        try:
            self.find(locator, timeout)
            return True
        except TimeoutException:
            return False

    def is_element_enabled(self, locator) -> bool:
        """Check if element is enabled"""
        try:
            element = self.find(locator)
            return element.is_enabled()
        except TimeoutException:
            return False

    def is_element_visible(self, locator, timeout=5) -> bool:
        """Check if element is visible"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_to_disappear(self, locator, timeout=10):
        """Wait for element to disappear"""
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def find_by_accessibility_id(self, accessibility_id: str, timeout=None):
        """Find element by accessibility identifier"""
        return self.find((AppiumBy.ACCESSIBILITY_ID, accessibility_id), timeout)

    def find_by_text(self, text: str, partial: bool = True):
        """Find element by text content"""
        try:
            if partial:
                xpath = f"//XCUIElementTypeStaticText[contains(@name, '{text}')]"
            else:
                xpath = f"//XCUIElementTypeStaticText[@name='{text}']"
            return self.driver.find_element(AppiumBy.XPATH, xpath)
        except:
            return None
