# Appium Test Framework for iOS Login App

A comprehensive pytest-based Appium framework for automating the iOS Login Application, mirroring the Android automation framework structure.

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Test Structure](#test-structure)
- [Running Tests](#running-tests)
- [Test Cases](#test-cases)
- [Troubleshooting](#troubleshooting)

## Prerequisites

1. **Python 3.8+** installed on your system
2. **Xcode** installed (for iOS development and simulators)
3. **Appium Server** running (default: http://localhost:4723)
4. **iOS Simulator or Physical Device** 
   - For simulator: Configure via Xcode
   - For physical device: Requires UDID and proper provisioning
5. **Carthage or CocoaPods** (if required by Appium dependencies)
6. **iOS App** built and available (.app bundle or .ipa file)

## Installation

1. **Install Xcode (if not already installed):**
   
   - Download and install [Xcode](https://developer.apple.com/xcode/) from Mac App Store
   - Install Command Line Tools: `xcode-select --install`
   - Accept Xcode license: `sudo xcodebuild -license accept`

2. **Install Appium Server:**
   
   ```bash
   npm install -g appium
   ```
   
   For iOS, also install:
   ```bash
   npm install -g appium-xcuitest-driver
   ```

3. **Install Python dependencies:**
   ```bash
   cd tests
   pip install -r requirements.txt
   ```

4. **Start Appium Server:**
   ```bash
   appium
   ```
   Or use Appium Desktop application.

5. **Verify iOS device/simulator:**
   ```bash
   # List available simulators
   xcrun simctl list devices
   
   # List connected physical devices (requires Xcode)
   instruments -s devices
   ```

6. **Build and install the app:**
   - Build the iOS app in Xcode
   - For simulator: App will be installed automatically
   - For physical device: Requires proper code signing and provisioning

## Configuration

### Environment Variables

**Optional:**
Create a `.env` file in the `tests` directory or set environment variables:

```bash
# Appium Server
APPIUM_SERVER_URL=http://localhost:4723

# iOS Configuration
IOS_PLATFORM_VERSION=17.0
DEVICE_NAME=iPhone 15
UDID=  # Optional: For physical devices
APP_BUNDLE_ID=com.iosFlight.iosFlight

# App Path (optional - if you want to install app automatically)
APP_PATH=/path/to/your/app.app
```

### App Configuration

Edit `config/app_config.py` to modify:
- App bundle ID
- Test credentials
- Timeouts
- Desired capabilities

**Note:** iOS app bundle ID should match: `com.iosFlight.iosFlight`

## Test Structure

```
tests/
├── config/
│   └── app_config.py          # Appium configuration
├── pages/
│   ├── base_page.py           # Base page object class
│   ├── login_screen.py        # Login screen page object
│   └── success_screen.py      # Success screen page object
├── conftest.py                # Pytest fixtures
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Python dependencies
├── test_login_validation.py   # Validation tests (TC-VAL-001, TC-VAL-002)
├── test_navigation.py         # Navigation tests (TC-NAV-003)
├── test_lockout.py            # Lockout tests (TC-LOCK-004)
├── test_offline.py            # Offline tests (TC-OFF-005)
└── test_remember_me.py        # Remember me tests (TC-RM-006)
```

## Running Tests

### Run All Tests
```bash
cd tests
pytest
```

### Run Specific Test File
```bash
pytest test_login_validation.py
```

### Run Specific Test Case
```bash
pytest test_login_validation.py::TestLoginValidation::test_tc_val_001_login_button_exists_enabled_successful_login
```

### Run Tests by Marker
```bash
# Run only smoke tests
pytest -m smoke

# Run only security tests
pytest -m security

# Run multiple markers
pytest -m "smoke or regression"
```

### Run Tests in Parallel
```bash
pytest -n auto  # Uses all CPU cores
pytest -n 2     # Uses 2 workers
```

### Generate HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

### Verbose Output
```bash
pytest -v
pytest -vv  # Even more verbose
```

## Test Cases

### TC-VAL-001: Login Button Exists, Enabled and Successful Login
- **File**: `test_login_validation.py`
- **Test**: `test_tc_val_001_login_button_exists_enabled_successful_login`
- **Description**: Verifies login button exists, is enabled, and successful login with valid credentials

### TC-VAL-002: Wrong Credentials Show Error Message
- **File**: `test_login_validation.py`
- **Test**: `test_tc_val_002_wrong_credentials_shows_error_message`
- **Description**: Verifies error message is displayed and persists when invalid credentials are entered

### TC-NAV-003: Successful Login Navigates to Target Screen
- **File**: `test_navigation.py`
- **Test**: `test_tc_nav_003_successful_login_navigates_to_target_screen`
- **Description**: Verifies navigation to success screen after successful login

### TC-LOCK-004: Lockout Triggers on 3rd Consecutive Failure
- **File**: `test_lockout.py`
- **Test**: `test_tc_lock_004_lockout_triggers_on_3rd_consecutive_failure`
- **Description**: Verifies account lockout after 3 failed login attempts

### TC-OFF-005: Offline Blocks Login and Shows Message
- **File**: `test_offline.py`
- **Test**: `test_tc_off_005_offline_blocks_login_and_shows_message`
- **Description**: Verifies offline message is shown and login is blocked when network is disabled
- **Note**: iOS network control is limited and may require manual device configuration

### TC-RM-006: Remember Me Persists Credentials Across App Restart
- **File**: `test_remember_me.py`
- **Test**: `test_tc_rm_006_remember_me_persists_credentials_across_app_restart`
- **Description**: Verifies credentials are auto-filled after app restart when remember me is checked

## Page Object Model

The framework uses Page Object Model (POM) pattern:

- **BasePage**: Base class with common element interaction methods
- **LoginScreen**: Methods for interacting with login screen elements
- **SuccessScreen**: Methods for interacting with success screen elements

All elements are identified using `accessibilityIdentifier` attributes (as per the iOS app's accessibility identifiers).

## Accessibility Identifiers

The iOS app uses SwiftUI accessibility identifiers. Reference elements:

**Login Screen:**
- `login_title`
- `username_field`
- `password_field`
- `remember_me_checkbox`
- `remember_me_label`
- `login_button`
- `error_message`
- `lockout_message`
- `offline_indicator`
- `failure_count`

**Success Screen:**
- `success_icon`
- `success_message`
- `username_card`
- `welcome_text`
- `username_display`
- `logout_button`

## Troubleshooting

### Appium Connection Issues
- Verify Appium server is running: `curl http://localhost:4723/wd/hub/status`
- Check iOS simulator is booted: `xcrun simctl list devices`
- Verify device is available: `instruments -s devices`

### Element Not Found Errors
- Verify accessibility identifiers are correctly set in the iOS app
- Increase wait timeouts in `app_config.py`
- Check if app is in the correct state/screen
- Ensure app is properly built and signed

### App Installation Issues
- Ensure app is built for the correct target (simulator vs device)
- Check code signing for physical devices
- Verify bundle ID matches configuration
- Check if app is already installed: `xcrun simctl listapps booted | grep iosFlight`

### Network/Offline Test Issues
- iOS doesn't have direct network control like Android
- Network state must be managed manually via simulator/device settings
- Use Xcode's network condition tools or third-party simulators
- Physical devices require manual network toggling

### Timeout Issues
- Increase timeouts in `app_config.py`
- Add explicit waits in test code
- Check simulator/device performance
- Ensure Xcode Command Line Tools are properly installed

### XCUITest Driver Issues
- Ensure `appium-xcuitest-driver` is installed: `npm install -g appium-xcuitest-driver`
- Verify WebDriverAgent is properly built (auto-handled by Appium)
- Check Xcode and Command Line Tools are up to date

## Differences from Android Framework

1. **Network Control**: iOS has limited network control compared to Android. Offline tests may require manual configuration.

2. **Element Identification**: iOS uses `accessibilityIdentifier` instead of Android's `testTag`.

3. **App Management**: iOS uses bundle IDs instead of package/activity names.

4. **Device Management**: iOS requires Xcode for simulator/device management.

5. **Build Requirements**: iOS apps require code signing for physical devices.

## Best Practices

1. **Always use fixtures**: Use `fresh_app_state` fixture for tests that need clean state
2. **Wait for elements**: Don't assume elements are immediately available
3. **Clean up**: Tests should clean up after themselves (handled by fixtures)
4. **Isolated tests**: Each test should be independent and not rely on others
5. **Meaningful assertions**: Include clear error messages in assertions
6. **Platform-specific handling**: Be aware of iOS-specific behaviors and limitations

## Reporting

Test reports are generated in `tests/reports/` directory:
- HTML report: `report.html`
- Console output with timestamps
- Failed test screenshots (if configured)

## Contributing

When adding new tests:
1. Follow existing naming conventions
2. Use appropriate markers (`@pytest.mark.smoke`, etc.)
3. Add docstrings explaining test purpose
4. Update this README if adding new test categories
5. Ensure accessibility identifiers are added to the iOS app

## Support

For issues or questions:
1. Check logs in `tests/reports/`
2. Enable verbose logging: `pytest -vv`
3. Check Appium server logs
4. Review device logs: `xcrun simctl spawn booted log stream`
5. Check Xcode console for app-specific errors
