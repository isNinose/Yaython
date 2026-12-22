# Regression fixtures use only the synthetic settings in tests/conftest.py.
from yaython._config import (
    DEFAULT_API_KEY,
    DEFAULT_API_VERSION_KEY,
    DEFAULT_API_VERSION_NAME,
)
from yaython.signing import (
    generate_signed_info_at,
    generate_signed_version,
    generate_x_jwt,
)


def test_signed_info_golden_vector():
    got = generate_signed_info_at(
        api_key=DEFAULT_API_KEY,
        device_uuid="00000000-0000-0000-0000-000000000000",
        timestamp=1700000000,
    )
    assert got.timestamp == 1700000000
    assert got.value == '2c1b268897bfb056e43f67fb4a77db7f'


def test_signed_version_golden_vector():
    got = generate_signed_version(
        api_version_key=DEFAULT_API_VERSION_KEY,
        api_version_name=DEFAULT_API_VERSION_NAME,
    )
    assert got == 'cJDUbo1ObHWyQm51FBqYml4QUXf8jmECgllLr6jC2rw='


def test_x_jwt_golden_vector():
    got = generate_x_jwt(
        api_version_key=DEFAULT_API_VERSION_KEY, now=1700000000
    )
    assert got == (
        'eyJhbGciOiJIUzI1NiJ9.eyJpYXQiOjE3MDAwMDAwMDAsImV4cCI6MTcwMDAwMDAwNX0.6o9TZlg0eql7oXxz6tCcN32tGEYmbxkYCp6tKgq9oxA'
    )
