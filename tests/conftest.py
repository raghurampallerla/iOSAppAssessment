"""
Pytest configuration and fixtures for Appium iOS tests
"""
import pytest
from appium import webdriver
from appium.options.ios import XCUITestOptions
from typing import Generator
import time
import sys

from config.app_config import AppConfig


@pytest.fixture(scope="session")
def driver() -> Generator[webdriver.Remote, None, None]:
    """
    Main Appium driver fixture - creates and closes driver session for iOS
    """
    options = XCUITestOptions()
    
    # Set all capabilities
    options = AppConfig.get_desired_capabilities()

    # Create driver instance
    driver = webdriver.Remote(
        command_executor=AppConfig.APPIUM_SERVER_URL,
        options=options
    )
    
    # Set implicit wait
    driver.implicitly_wait(30)
    
    yield driver
    
    # Cleanup
    try:
        driver.quit()
    except Exception:
        pass


@pytest.fixture(scope="function")
def reset_app(driver: webdriver.Remote) -> Generator[None, None, None]:
    """
    Reset app state before each test
    """
    try:
        # Terminate the app to reset state
        driver.terminate_app(AppConfig.APP_BUNDLE_ID)
        time.sleep(1)
        
        # Activate the app (this will restart it)
        driver.activate_app(AppConfig.APP_BUNDLE_ID)
        time.sleep(2)  # Wait for app to restart
    except Exception as e:
        print(f"Warning: Could not reset app: {e}")
    
    yield
    
    # Optional: Cleanup after test
    pass


@pytest.fixture(scope="function")
def fresh_app_state(driver: webdriver.Remote, reset_app) -> Generator[None, None, None]:
    """
    Ensures app is in fresh state - clears app data if needed
    Also ensures network is enabled (previous tests may have disabled it)
    """
    # For iOS, network state management is more limited than Android
    # We'll just reset the app state
    
    try:
        # Terminate the app
        driver.terminate_app(AppConfig.APP_BUNDLE_ID)
        time.sleep(1)
        
        # Activate the app (this will restart it fresh)
        driver.activate_app(AppConfig.APP_BUNDLE_ID)
        time.sleep(2)
    except Exception as e:
        print(f"Warning: Could not reset app state: {e}")
    
    yield


@pytest.fixture(scope="function")
def wait_for_element(driver: webdriver.Remote):
    """
    Helper fixture for explicit waits
    """
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from appium.webdriver.common.appiumby import AppiumBy
    
    def _wait(by: AppiumBy, value: str, timeout: int = AppConfig.EXPLICIT_WAIT):
        return WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )
    
    return _wait


@pytest.fixture(scope="function")
def login_screen(driver: webdriver.Remote, fresh_app_state):
    """
    Fixture that returns LoginScreen page object
    """
    from pages.login_screen import LoginScreen
    return LoginScreen(driver)


@pytest.fixture(scope="function")
def enable_network(driver: webdriver.Remote):
    """
    Fixture to enable network (for offline tests)
    Note: iOS network control is limited - this is a placeholder
    """
    def _enable():
        # iOS doesn't have direct network control like Android
        # Network state is managed by the simulator/device settings
        # This would need to be handled manually or via device configuration
        print("Note: iOS network control requires manual device/simulator configuration")
        time.sleep(2)
    
    return _enable


@pytest.fixture(scope="function")
def disable_network(driver: webdriver.Remote):
    """
    Fixture to disable network (for offline tests)
    Note: iOS network control is limited - this is a placeholder
    """
    def _disable():
        # iOS doesn't have direct network control like Android
        # Network state is managed by the simulator/device settings
        # This would need to be handled manually or via device configuration
        print("Note: iOS network control requires manual device/simulator configuration")
        time.sleep(2)
    
    yield _disable
    
    # Re-enable network after test
    try:
        _enable = enable_network(driver)
        _enable()
    except Exception as e:
        print(f"Warning: Could not re-enable network: {e}")
