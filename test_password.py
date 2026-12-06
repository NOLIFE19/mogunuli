import pytest

from password import User


@pytest.fixture
def user():
    return User("Lasha", "Beridze", 24, "lasha24", "Ab7!xYz9")


@pytest.mark.parametrize(
    "password",
    [
        pytest.param("Ab7!xYz9", id="minimum-eight-characters"),
        pytest.param("Qm9@trV6x", id="more-than-eight-characters"),
        pytest.param("Ab7!axA9", id="same-character-twice"),
        pytest.param("Ab7#xYz9", id="hash-symbol"),
        pytest.param("Ab7(xYz9", id="opening-parenthesis"),
        pytest.param("Ab7*xYz9", id="asterisk"),
    ],
)
def test_valid_password(user, password):
    user.password = password

    assert user.password_validator() == "Password is valid."


@pytest.mark.parametrize(
    ("password", "expected_rule"),
    [
        pytest.param("", "at least 8", id="empty-password"),
        pytest.param("A", "at least 8", id="one-character"),
        pytest.param("Ab7!xYz", "at least 8", id="seven-characters"),
        pytest.param("ab7!xyz9", "uppercase", id="lowercase-only-letters"),
        pytest.param("mn5@pqrs", "uppercase", id="no-uppercase-with-at-sign"),
        pytest.param("k7!mno9p", "uppercase", id="no-uppercase-with-two-digits"),
        pytest.param("AB7!XYZ9", "lowercase", id="uppercase-only-letters"),
        pytest.param("MN5@PQRS", "lowercase", id="no-lowercase-with-at-sign"),
        pytest.param("K7!MNO9P", "lowercase", id="no-lowercase-with-two-digits"),
        pytest.param("Abc!xYzm", "at least one digit", id="letters-and-exclamation"),
        pytest.param("QmT@raVx", "at least one digit", id="letters-and-at-sign"),
        pytest.param("AbC!xY#z", "at least one digit", id="two-symbols-without-digit"),
        pytest.param("Ab7xxYz9", "special character", id="letters-and-digits-only"),
        pytest.param("Ab7-xYz9", "special character", id="hyphen-is-not-allowed-symbol"),
        pytest.param("Ab7_xYz9", "special character", id="underscore-is-not-allowed-symbol"),
        pytest.param("Ab7!xxx9", "more than twice", id="three-consecutive-letters"),
        pytest.param("Ab7!xyxzx", "more than twice", id="three-separated-letters"),
        pytest.param("Ab7!x7y7", "more than twice", id="three-separated-digits"),
        pytest.param("Lasha7!Q", "cannot contain", id="name-at-start"),
        pytest.param("Q7!LASHAm", "cannot contain", id="name-in-uppercase"),
        pytest.param("Q7!BeridzeX", "cannot contain", id="lastname-in-middle"),
        pytest.param("Q7!BERIDZEm", "cannot contain", id="lastname-in-uppercase"),
        pytest.param("Qx!24mV9", "cannot contain", id="age-in-middle"),
        pytest.param("Qx!mV9z24", "cannot contain", id="age-at-end"),
    ],
)
def test_invalid_password(user, password, expected_rule):
    user.password = password

    result = user.password_validator()

    assert expected_rule in result
