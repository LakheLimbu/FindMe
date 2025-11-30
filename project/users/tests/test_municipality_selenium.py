import os
import time
import unittest
from django.contrib.staticfiles.testing import StaticLiveServerTestCase

try:
    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
except Exception:
    webdriver = None


class MunicipalitySelectSeleniumTest(StaticLiveServerTestCase):
    """Integration test: verify municipality select is populated when district changes.

    Requires: Selenium and a webdriver (geckodriver/chromedriver) in PATH.
    Run with: `python manage.py test users.tests.test_municipality_selenium` after installing dependencies.
    """

    @unittest.skipUnless(webdriver, "selenium not installed")
    def setUp(self):
        # prefer geckodriver (Firefox) if available
        try:
            self.browser = webdriver.Firefox()
        except Exception:
            try:
                self.browser = webdriver.Chrome()
            except Exception:
                self.skipTest('No webdriver available (geckodriver/chromedriver)')

        # create or get a test user
        from users.models import User, Profile
        user, created = User.objects.get_or_create(email='selenium@test.local', defaults={'full_name': 'Selenium Test'})
        if created:
            user.set_password('password')
            user.save()
        Profile.objects.get_or_create(user=user)
        self.user = user

    def tearDown(self):
        if getattr(self, 'browser', None):
            self.browser.quit()

    def test_municipality_populates_on_district_change(self):
        # log in via the login page
        self.browser.get(self.live_server_url + '/login/')
        # simple login form: email/password
        email = self.browser.find_element(By.NAME, 'email')
        password = self.browser.find_element(By.NAME, 'password')
        email.send_keys(self.user.email)
        password.send_keys('password')
        password.submit()

        # wait for dashboard load
        WebDriverWait(self.browser, 10).until(EC.url_contains('/dashboard'))

        # find district select
        district = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located((By.NAME, 'district'))
        )
        # select first district (option index 1)
        options = district.find_elements(By.TAG_NAME, 'option')
        if len(options) < 2:
            self.skipTest('No districts available to test')
        first_value = options[1].get_attribute('value')
        district.find_element(By.CSS_SELECTOR, f'option[value="{first_value}"]').click()

        # wait for municipality options to appear (more than 1 option)
        muni = WebDriverWait(self.browser, 10).until(
            EC.presence_of_element_located((By.NAME, 'municipality'))
        )

        def muni_has_options(driver):
            el = driver.find_element(By.NAME, 'municipality')
            return len(el.find_elements(By.TAG_NAME, 'option')) > 1

        WebDriverWait(self.browser, 10).until(muni_has_options)
        # assert that municipality now has options
        munis = muni.find_elements(By.TAG_NAME, 'option')
        self.assertGreater(len(munis), 1, 'Municipality select was not populated')
