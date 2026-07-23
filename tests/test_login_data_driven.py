import time

import pytest
import os
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from playwright.sync_api import expect   
from utils.data_reader_util import read_csv_data,read_excel_data,read_json_data


current_dir = os.path.dirname(os.path.abspath(__file__))
csv_file_path = os.path.join(current_dir, "..", "testdata", "logindata.csv")
# Load/ read data from test data file
csv_data = read_csv_data(csv_file_path)



# @pytest.mark.regression
@pytest.mark.parametrize("testName,email,password,expected",csv_data)
def test_user_login_data_driven(page,testName,email,password,expected):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account_page = MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.login(email,password)
    time.sleep(3)

    if expected=="success":
        expect(my_account_page.get_my_account_page_heading()).to_be_visible(timeout=3000)
    else:
       expect(login_page.get_login_error()).to_be_visible(timeout=3000)

    