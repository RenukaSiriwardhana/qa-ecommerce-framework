def test_login_success(page):
    # use the page fixture to perform login test
    
    # go to saucedemo.com
    page.goto("https://www.saucedemo.com/")
    
    # fill username and password
    page.fill("#user-name", "standard_user")
    page.fill("#password", "secret_sauce")
    
    # click login button
    page.click("#login-button")
    
    # check title
    assert page.title() == "Swag Labs"
    
    print("✅ Test Passed! Login successful!")


def test_login_invalid_password(page):
    # new test for invalid login
    
    page.goto("https://www.saucedemo.com/")
    
    page.fill("#user-name", "standard_user")
    page.fill("#password", "wrong_password") # වැරදි password!
    
    page.click("#login-button")
    
    # this time we expect an error message to appear
    # check if the error message is visible
    error_message = page.locator("h3[data-test='error']")
    assert error_message.is_visible()
    
    print("✅ Test Passed! Invalid login blocked correctly.")