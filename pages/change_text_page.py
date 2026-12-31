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
