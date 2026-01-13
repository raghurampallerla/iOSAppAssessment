# Quick Start Guide - iOS Automation Framework

This guide will help you get started with the iOS automation framework quickly.

## Prerequisites Checklist

- [ ] Python 3.8+ installed
- [ ] Xcode installed (for iOS simulators)
- [ ] Appium server installed (`npm install -g appium`)
- [ ] iOS app built and available
- [ ] iOS simulator or physical device ready

## Quick Setup (5 minutes)

### 1. Install Python Dependencies

```bash
cd framework_IOS_App/framework_IOS/tests
pip install -r requirements.txt
```

### 2. Start Appium Server

```bash
appium
```

Keep this terminal window open.

### 3. Configure App Settings (if needed)

Edit `config/app_config.py` if you need to change:
- Bundle ID: `APP_BUNDLE_ID`
- Simulator version: `PLATFORM_VERSION`
- Device name: `DEVICE_NAME`

### 4. List Available Simulators

```bash
xcrun simctl list devices
```

Note the device name and iOS version you want to use.

### 5. Update Configuration (if needed)

Update `app_config.py`:
```python
PLATFORM_VERSION = "17.0"  # Match your simulator
DEVICE_NAME = "iPhone 15"   # Match your simulator
```

### 6. Run Your First Test

```bash
pytest test_login_validation.py::TestLoginValidation::test_tc_val_001_login_button_exists_enabled_successful_login -v
```

## Running Common Test Scenarios

### Run All Smoke Tests
```bash
pytest -m smoke
```

### Run All Security Tests
```bash
pytest -m security
```

### Run Specific Test File
```bash
pytest test_login_validation.py -v
```

### Generate HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

## Common Issues and Solutions

### Issue: "Appium server not running"
**Solution**: Start Appium in a separate terminal: `appium`

### Issue: "No devices found"
**Solution**: 
- Boot a simulator: `xcrun simctl boot "iPhone 15"`
- Or list devices: `xcrun simctl list devices`

### Issue: "Element not found"
**Solution**: 
- Verify app is installed: Check simulator for the app
- Increase wait timeouts in `app_config.py`
- Check accessibility identifiers in the iOS app code

### Issue: "Bundle ID mismatch"
**Solution**: Update `APP_BUNDLE_ID` in `app_config.py` to match your app's bundle ID

## Next Steps

1. Review the full [README.md](README.md) for detailed documentation
2. Explore test files to understand test structure
3. Customize configuration for your environment
4. Add new tests following the existing pattern

## Need Help?

- Check `tests/reports/` for detailed test reports
- Review Appium server logs in the terminal where Appium is running
- Enable verbose output: `pytest -vv`
