
import requests


def test_privacy_page_loads(base_url):
    response = requests.get(base_url + "/privacy/", timeout=5)
    assert response.status_code == 200
    assert "Privacy notice" in response.text


def test_cookie_page_loads(base_url):
    response = requests.get(base_url + "/cookies/", timeout=5)
    assert response.status_code == 200
    assert "Cookie notice" in response.text


def test_accessibility_page_loads(base_url):
    response = requests.get(base_url + "/accessibility/", timeout=5)
    assert response.status_code == 200
    assert "Accessibility Statement" in response.text
