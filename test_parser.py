import pytest
from crawler import Parser


@pytest.fixture
def parser():
    return Parser("example.com")


def test_is_valid_url_same_domain(parser):
    parser = Parser("example.com")
    assert parser.is_valid_url("https://example.com/page")
    assert parser.is_valid_url("http://example.com/other")

def test_is_valid_url_different_domain(parser):
    parser = Parser("example.com")
    assert not parser.is_valid_url("https://other.com")
    assert not parser.is_valid_url("https://sub.example.com")


def test_extract_links(parser):
    html = """
    <html>
      <body>
        <a href="/about">About</a>
        <a href="https://example.com/contact">Contact</a>
        <a href="https://other.com/page">Other</a>
        <a href="#fragment">Fragment</a>
      </body>
    </html>
    """
    links = parser.extract_links(html, "https://example.com")

    assert "https://example.com/about" in links
    assert "https://example.com/contact" in links
    assert "https://other.com/page" not in links
    assert not any("#" in link for link in links)
