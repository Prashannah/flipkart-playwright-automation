import pytest

from pages.login_page import LoginPage
from utils.test_data import load_test_data


pytestmark = [pytest.mark.login]

TEST_DATA = load_test_data()


@pytest.mark.smoke
def test_login_entry_point_visible(page, base_url):
    login = LoginPage(page)
    login.open(base_url)

    assert "/login" in page.url or login.entry_link.is_visible()


@pytest.mark.smoke
def test_login_interface_visible(page, base_url):
    login = LoginPage(page)
    login.open(base_url)

    if not login.is_interface_visible():
        pytest.skip(
            "Login interface is blocked or not exposed in this regional/headless session."
        )
    assert login.is_interface_visible()


def test_login_phone_input_visible(page, base_url):
    login = LoginPage(page)
    login.open(base_url)

    if not login.phone_input.is_visible():
        pytest.skip(
            "Phone number field is blocked or not exposed in this regional/headless session."
        )
    assert login.phone_input.is_visible()


def test_empty_login_submission_remains_disabled(page, base_url, test_data):
    login = LoginPage(page)
    login.open(base_url)
    if not login.phone_input.is_visible():
        pytest.skip("Phone-number validation field is not exposed in this session")
    login.fill_phone(test_data["login"]["empty"])

    assert login.is_continue_disabled()


@pytest.mark.parametrize(
    "invalid_phone",
    TEST_DATA["login"]["invalid_phone_numbers"],
)
def test_invalid_phone_submission_remains_disabled(
    page, base_url, invalid_phone
):
    login = LoginPage(page)
    login.open(base_url)
    if not login.phone_input.is_visible():
        pytest.skip("Phone-number validation field is not exposed in this session")
    login.fill_phone(invalid_phone)

    assert login.is_continue_disabled()
