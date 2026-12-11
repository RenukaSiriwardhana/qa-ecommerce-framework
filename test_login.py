def test_login_success(logged_in_page):
    page = logged_in_page
    assert page.title() == "Swag Labs"
    print("✅ Login Test Passed!")


def test_checkout_empty_fields(logged_in_page):
    page = logged_in_page
    page.locator(".btn_inventory").first.click()
    page.click(".shopping_cart_link")
    page.click("#checkout")
    page.click("#continue")
    
    error_message = page.locator("h3[data-test='error']")
    assert "First Name is required" in error_message.inner_text()
    print("✅ Checkout Test Passed!")