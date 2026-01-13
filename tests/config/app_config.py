"""
Appium Configuration for iOS App Testing
"""
# import os
# from typing import Dict, Any


# class AppConfig:
#     """Configuration class for Appium iOS tests"""
    
#     # Appium Server Configuration
#     APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL", "http://localhost:4723")
    
#     # iOS App Configuration
#     APP_BUNDLE_ID = os.getenv("APP_BUNDLE_ID", "com.iosFlight.iosFlight")
#     APP_PATH = os.getenv("APP_PATH", "")  # Path to .app or .ipa file if needed
    
#     # iOS Device Configuration
#     PLATFORM_VERSION = os.getenv("IOS_PLATFORM_VERSION") or "18.0"
#     DEVICE_NAME = os.getenv("DEVICE_NAME") or "iPhone 16 Pro"
#     UDID = os.getenv("UDID", "")  # Device UDID if using physical device
    
#     # Test Credentials (matching Android app)
#     VALID_USERNAME = "admin"
#     VALID_PASSWORD = "password123"
#     INVALID_USERNAME = "invalid_user"
#     INVALID_PASSWORD = "wrongpass"
    
#     # Timeouts (in seconds)
#     IMPLICIT_WAIT = 10
#     EXPLICIT_WAIT = 20
    
#     # Test Data
#     LOCKOUT_DURATION_SECONDS = 60  # 1 minute as per app code
    
#     @classmethod
#     def get_desired_capabilities(cls) -> Dict[str, Any]:
#         """Get desired capabilities for Appium iOS session"""
#         caps = {
#             "platformName": "iOS",
#             "platformVersion": cls.PLATFORM_VERSION,
#             "deviceName": cls.DEVICE_NAME,
#             "automationName": "XCUITest",
#             "bundleId": cls.APP_BUNDLE_ID,
#             "noReset": False,  # Set to True if you want to preserve app state
#             "fullReset": False,  # Set to True for clean install
#             "newCommandTimeout": 300,
#             "autoAcceptAlerts": True,
#             "autoDismissAlerts": False,
#             "wdaLaunchTimeout": 60000,
#             "wdaConnectionTimeout": 60000,
#         }
        
#         # Add UDID if provided (for physical devices)
#         if cls.UDID:
#             caps["udid"] = cls.UDID
        
#         # Add app path if provided
#         if cls.APP_PATH and os.path.exists(cls.APP_PATH):
#             caps["app"] = cls.APP_PATH
        
#         # Use simulator if no UDID provided
#         if not cls.UDID:
#             caps["platformVersion"] = cls.PLATFORM_VERSION
#             caps["deviceName"] = cls.DEVICE_NAME
        
#         return caps

from appium.options.ios import XCUITestOptions
import os


class AppConfig:

    APPIUM_SERVER_URL = os.getenv("APPIUM_SERVER_URL") or "http://localhost:4723"
                                                   
    APP_BUNDLE_ID = os.getenv("APP_BUNDLE_ID") or "com.iosFlight.iosFlight"
   
    APP_PATH = os.getenv("APP_PATH") or ""

    PLATFORM_VERSION = os.getenv("IOS_PLATFORM_VERSION") or "18.0"
    DEVICE_NAME = os.getenv("DEVICE_NAME") or "iPhone 16 Pro"
    UDID = os.getenv("UDID") or ""

    # Test Credentials
    VALID_USERNAME = os.getenv("VALID_USERNAME") or "admin"
    VALID_PASSWORD = os.getenv("VALID_PASSWORD") or "password123"
    INVALID_USERNAME = os.getenv("INVALID_USERNAME") or "invalid_user"
    INVALID_PASSWORD = os.getenv("INVALID_PASSWORD") or "wrongpass"
    # (optional but useful)
    LOCKOUT_DURATION_SECONDS = int(os.getenv("LOCKOUT_DURATION_SECONDS") or "60")


    @classmethod
    def get_desired_capabilities(cls) -> XCUITestOptions:
        options = XCUITestOptions()
        options.platform_name = "iOS"
        options.automation_name = "XCUITest"
        options.device_name = cls.DEVICE_NAME
        options.platform_version = cls.PLATFORM_VERSION
        options.app="/Users/rpallerla/Library/Developer/Xcode/DerivedData/iosFlight-hczumzttnkdgvuavlggcnmgdpdhh/Build/Products/Debug-iphonesimulator/iosFlight.app"
        
        options.no_reset = False
        options.new_command_timeout = 300
        options.auto_accept_alerts = True
        options.wda_launch_timeout = 80000
        options.wda_connection_timeout = 100000
        options.implicit_wait_timeout = 80000
        options.show_xcode_log = True
        if cls.UDID:
            options.udid = cls.UDID

        if cls.APP_PATH and os.path.exists(cls.APP_PATH):
            options.app = cls.APP_PATH

        return options