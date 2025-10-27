import pytest
from selenium import webdriver

from pytest_metadata.plugin import metadata_key

# In pytest there is a mechanism to add custom command-line options, and it’s done through a hook called pytest_addoption(parser),
# not a direct 'addoption' method on pytest itself. You define this hook inside your conftest.py file, and pytest will discover it automatically.

def pytest_addoption(parser):                                                 #This will get the value from CLI / hooks
    parser.addoption("--browser",action="store",default="chrome",
                     help="Specify the browser: chrome or firefox or edge")


@pytest.fixture()
def browser(request):                                                         #This will return the Browser value to 'setup' method.
    return request.config.getoption("--browser")                              #To access 'pytest_addoption(parser) in our tests we need fixture'


@pytest.fixture()
def setup(browser):

    if browser == "chrome":
        driver = webdriver.Chrome()
        print("Launching Chrome Browser..........")

    elif browser == "firefox":
        driver = webdriver.Firefox()
        print("Launching Firefox Browser..........")

    elif browser == "edge":
        driver = webdriver.Edge()
        print("Launching Edge Browser..........")

    elif browser == "ie":
        driver = webdriver.Ie()
        print("Launching Internet Explorer Browser..........")

    else:
        raise ValueError("Unsupported Browser")
    return driver


'''
# Quick gotchas & tips

- Where to define pytest_addoption: put it in conftest.py. Otherwise pytest might not pick it up early enough.
- Fixture definition order in file: does not matter. Pytest resolves fixtures by name and dependency graph, not by textual order.
- Default fixture scope is function. If you want one browser per test class set @pytest.fixture(scope="class").
- If you don't quit the driver, browser windows will remain open (resource leak).
- To see print() output while running tests, run pytest with -s (e.g., pytest -q -s --browser=chrome).
- Command to run: pytest path/to/test_file.py::test_name --browser=firefox
'''

########################################## Generate Pytest HTML Test Reports ###########################################


# We need to import 'pytest-metadata' plugin since,The Environment section is provided by the pytest-metadata plugin,
# and can be accessed via the pytest_configure and pytest_sessionfinish hooks:
# To modify the Environment section before tests are run, use pytest_configure:

# It is hook for Adding Environment info to the HTML Report
def pytest_configure(config):
    config.stash[metadata_key]['Project Name'] = 'E-commerce Project, nopcommerce'
    config.stash[metadata_key]['Test Module Name'] = 'Admin Login Tests'
    config.stash[metadata_key]['Tester Name'] = 'Prakash'

# It is hook to delete/modify Environment info in the HTML Report
@pytest.mark.optionalhook
def pytest_metadata(metadata):
    metadata.pop('JAVA_HOME', None)
    metadata.pop('Plugins', None)











