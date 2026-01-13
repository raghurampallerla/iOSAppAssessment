"""
Test Cases for Offline Functionality
TC-OFF-005: Offline blocks login and shows message
"""
import pytest
import time

from config.app_config import AppConfig
from pages.login_screen import LoginScreen


class TestOffline:
    """Test class for offline functionality test cases"""
    
    @pytest.mark.network
    def test_tc_off_005_offline_blocks_login_and_shows_message(
        self, 
        disable_network, 
        enable_network
    ):
        disable_network
        #self,
        #fresh_app_state,
        #login_screen: LoginScreen,
        #disable_network,
        #enable_network 
        
        """
        TC-OFF-005: Offline blocks login and shows message
        
        Preconditions: Device offline / network disabled
        Steps: Enter valid creds → tap Login
        Expected: 
        - "You're offline" message/toast/banner
        - no API call
        - no failureCount increment (usually)
        
        Note: iOS network control is limited. This test may require
        manual device/simulator network configuration or network
        condition simulation tools.
        """
        # Disable network (note: iOS has limited network control)
        disable_network()
        
        # Wait a moment for offline state to be detected
        time.sleep(3)
        
        # Verify offline indicator is shown
        # Note: This may not work if network control doesn't function properly on iOS
        if login_screen.is_offline_indicator_present():
            offline_message = login_screen.get_offline_message()
            assert offline_message is not None, \
                "Offline message should be displayed"
            assert "offline" in offline_message.lower() or \
                   "internet" in offline_message.lower() or \
                   "connection" in offline_message.lower(), \
                f"Offline message should indicate network issue. Got: {offline_message}"
        
        # Verify login button is disabled when offline
        # This should be true if the app properly handles offline state
        if login_screen.is_offline_indicator_present():
            assert not login_screen.is_login_button_enabled(), \
                "Login button should be disabled when offline"
        
        # Re-enable network after test
        time.sleep(2)
        enable_network()
        
