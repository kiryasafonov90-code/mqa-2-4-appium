import unittest

from appium import webdriver
from appium.options.android import UiAutomator2Options

from pages.change_text_page import ChangeTextPage


class ChangeTextTests(unittest.TestCase):
    def setUp(self):
        options = UiAutomator2Options().load_capabilities({
            "appium:deviceName": "Android",
            "appium:appPackage": "ru.netology.testing.uiautomator",
            "appium:appActivity": ".MainActivity",
        })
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
