"""
Test Case: User Registration Functionality

===========================================
Test Steps
===========================================

1. Open the application in the browser.
2. Navigate to the "My Account" menu and click on "Register".
3. Enter user details:
   - First Name
   - Last Name
   - Email
   - Telephone Number
   - Password and Confirm Password
4. Accept the Privacy Policy checkbox.
5. Click on the "Continue" button.
6. Verify that the account creation confirmation message is displayed.

Expected Result:
----------------
After submitting valid details, the system should display the message:
"Your Account Has Been Created!"
"""

from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utils.random_data_util import RandomDataUtil
from playwright.sync_api import expect,Page

def test_user_registration(page:Page):
    homePage = HomePage(page)
    registrationPage = RegistrationPage(page)
    random_data = RandomDataUtil() 


    homePage.click_my_account()
    homePage.click_register()

    first_name= random_data.get_first_name()
    last_name = random_data.get_last_name()
    email = random_data.get_email()
    password = random_data.get_password()
    phone = random_data.get_phone_number()

    registrationPage.set_first_name(first_name)
    registrationPage.set_last_name(last_name)
    registrationPage.set_email(email)
    registrationPage.set_password(password)
    registrationPage.set_confirm_password(password)
    registrationPage.set_telephone(phone)

    registrationPage.set_privacy_policy()
    page.wait_for_timeout(4000)
    registrationPage.click_continue()
    page.wait_for_timeout(3000)
    

    cnf_msg = registrationPage.get_confirmation_msg()
    expect(cnf_msg).to_have_text("Your Account Has Been Created!")


