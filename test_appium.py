import os
import unittest
from pathlib import Path

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait


class ChangeTextPage:
    def __init__(self, driver):
        self.driver = driver

    def element(self, name):
        return self.driver.find_element(
            AppiumBy.ID, f"ru.netology.testing.uiautomator:id/{name}"
        )

    def enter(self, text):
        field = self.element("userInput")
        field.clear()
        if text:
            field.send_keys(text)

    def change(self):
        self.element("buttonChange").click()

    def current_text(self):
        return self.element("textToBeChanged").text

    def open_result(self):
        self.element("buttonActivity").click()
        WebDriverWait(self.driver, 10).until(
            lambda driver: driver.current_activity.endswith(".ShowTextActivity")
        )
        return self.element("text").text


class ChangeTextTests(unittest.TestCase):
    def setUp(self):
        apk = Path(os.getenv("APP_APK", "app-debug.apk")).resolve(strict=True)
        options = UiAutomator2Options()
        options.device_name = "Android"
        options.app = str(apk)
        driver = webdriver.Remote("http://127.0.0.1:4723", options=options)
        self.addCleanup(driver.quit)
        driver.implicitly_wait(10)
        self.page = ChangeTextPage(driver)

    def test_blank_input_keeps_text(self):
        original = self.page.current_text()
        self.assertTrue(original.strip())
        for value in ("", "   "):
            with self.subTest(value=value):
                self.page.enter(value)
                self.page.change()
                self.assertEqual(original, self.page.current_text())

    def test_text_in_new_activity(self):
        text = "Netology 24"
        self.page.enter(text)
        self.assertEqual(text, self.page.open_result())


if __name__ == "__main__":
    unittest.main(verbosity=2)
