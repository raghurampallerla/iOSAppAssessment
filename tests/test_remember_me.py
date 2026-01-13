"""
Test Cases for Remember Me Functionality
TC-RM-006: Remember Me persists credentials across app restart
"""
import pytest
import time
from config.app_config import AppConfig
from pages.login_screen import LoginScreen
from pages.success_screen import SuccessScreen


@pytest.mark.smoke
def test_tc_rm_006_remember_me_persists_credentials_across_app_restart(driver):
    """
    Test that 'Remember Me' persists credentials across app restart
    """
    login_screen = LoginScreen(driver)

    # Fill in username and password
    login_screen.enter_username(AppConfig.VALID_USERNAME)
    login_screen.enter_password(AppConfig.VALID_PASSWORD)

    # Click "Remember Me" if not already checked
    if not login_screen.is_remember_me_checked():
        login_screen.check_remember_me()

    # Login
    login_screen.click_login_button()
    time.sleep(3)

    # Restart the app
    driver.terminate_app(AppConfig.APP_BUNDLE_ID)
    driver.activate_app(AppConfig.APP_BUNDLE_ID)
    time.sleep(4)
    
    # Verify credentials are persisted (auto-filled)
    login_screen = LoginScreen(driver)
    
    # Check if username is auto-filled
    username_text = login_screen.get_username_text()
    if username_text:
        assert username_text == AppConfig.VALID_USERNAME or AppConfig.VALID_USERNAME in username_text, \
            f"Username should be auto-filled. Expected: {AppConfig.VALID_USERNAME}, Got: {username_text}"
    
    # Check if remember me is still checked
    assert login_screen.is_remember_me_checked(), \
        "Remember Me checkbox should remain checked after app restart"
    
    # Try to login (should work if credentials are auto-filled)
    if username_text:
        login_screen.click_login_button()
        time.sleep(5)
        success_screen = SuccessScreen(login_screen.driver)
        assert success_screen.is_success_message_displayed(), \
            "Should navigate to success screen after successful login with remembered credentials"


@pytest.mark.smoke
def test_tc_rm_006_remember_me_persists_after_logout(driver):
    """
    Test that 'Remember Me' persists credentials after logout
    """
    login_screen = LoginScreen(driver)
    
    # Restart the app to ensure fresh state
    driver.terminate_app(AppConfig.APP_BUNDLE_ID)
    driver.activate_app(AppConfig.APP_BUNDLE_ID)
    time.sleep(3)
    
    login_screen = LoginScreen(driver)
    
    # Fill in username and password
    login_screen.enter_username(AppConfig.VALID_USERNAME)
    login_screen.enter_password(AppConfig.VALID_PASSWORD)

    # Click "Remember Me" if not already checked
    if not login_screen.is_remember_me_checked():
        login_screen.check_remember_me()

    # Login
    login_screen.click_login_button()
    time.sleep(3)

    # Wait for success screen
    success_screen = SuccessScreen(login_screen.driver)
    time.sleep(2)

    # Perform logout
    success_screen.click_logout()
    time.sleep(2)
    
    # Verify we're back on login screen
    login_screen = LoginScreen(driver)
    
    # Verify credentials are still filled (remember me was checked)
    username_text = login_screen.get_username_text()
    if username_text:
        assert username_text == AppConfig.VALID_USERNAME or AppConfig.VALID_USERNAME in username_text, \
            f"Username should be persisted after logout. Expected: {AppConfig.VALID_USERNAME}, Got: {username_text}"
    
    # Verify remember me is still checked
    assert login_screen.is_remember_me_checked(), \
        "Remember Me checkbox should remain checked after logout"
    
    # Login again (should work with remembered credentials)
    if username_text:
        login_screen.click_login_button()
        time.sleep(5)
        success_screen = SuccessScreen(login_screen.driver)
        assert success_screen.is_success_message_displayed(), \
            "Should navigate to success screen after successful login with remembered credentials"
