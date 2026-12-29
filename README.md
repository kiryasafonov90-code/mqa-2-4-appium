# 2.4. Автотесты Android-приложения с Appium

В [test_appium.py](test_appium.py) два теста на Python и unittest. Локаторы и действия с элементами собраны в классе ChangeTextPage.

1. После нажатия кнопки изменения текста исходная надпись должна сохраниться. Проверяются два варианта ввода — пустая строка и три пробела.
2. После ввода «Netology 24» и нажатия второй кнопки тест ждёт открытия ShowTextActivity и сравнивает текст на экране с введённой строкой.

## Запуск в Windows

Понадобятся Python 3.13, Node.js, JDK 17 и Android SDK. Задайте JAVA_HOME и ANDROID_HOME, добавьте в PATH каталоги bin JDK и platform-tools SDK.

Соберите [приложение из занятия 2.2](https://gitverse.ru/netology/mqa-homeworks/content/mqa-video/2.2%20UI%20Automator/sample) командой `.\gradlew.bat assembleDebug` в папке sample без кириллицы в пути. Скопируйте `app/build/outputs/apk/debug/app-debug.apk` в папку тестов или задайте полный путь в переменной APP_APK.

Запустите один эмулятор Android. Команда `adb devices` должна показать его в состоянии `device`.

При первой настройке выполните в PowerShell из папки тестов

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npm.cmd install -g appium@4.1.0 @appium/doctor
appium.cmd driver install uiautomator2@10.13.0
appium-doctor.cmd --android
~~~

Запустите сервер

~~~powershell
appium.cmd --address 127.0.0.1
~~~

В другом окне PowerShell из папки тестов запустите

~~~powershell
.\.venv\Scripts\python.exe test_appium.py
~~~

При успешном запуске unittest выведет `Ran 2 tests` и `OK`.

Проверено на эмуляторе Android 17 с Appium 4.1.0 и UiAutomator2 10.13.0. Оба теста прошли.
