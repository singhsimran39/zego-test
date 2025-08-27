import pytest
from crawler import Crawler

@pytest.mark.asyncio
async def test_crawler_visits_pages():
    crawler = Crawler("https://example.com")

    # Mock fetch to return HTML linking to next page
    async def mock_fetch(session, url):
        if url == "https://example.com":
            return '<a href="https://example.com/page1">Page1</a>'
        elif url == "https://example.com/page1":
            return '<a href="https://example.com/page2">Page2</a>'
        return ''

    crawler.fetch = mock_fetch

    await crawler.crawl()

    # Ensure all three pages were visited
    assert "https://example.com" in crawler.visited
    assert "https://example.com/page1" in crawler.visited
    assert "https://example.com/page2" in crawler.visited
