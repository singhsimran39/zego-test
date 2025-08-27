import asyncio
import aiohttp
from aiohttp import ClientError, ClientSession
from urllib.parse import urlparse, urljoin
import argparse
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin


class Parser:
    def __init__(self, domain):
        self.domain = domain

    def is_valid_url(self, url):
        parsed = urlparse(url)
        return parsed.scheme in {"http", "https"} and parsed.netloc == self.domain

    def extract_links(self, html, page_url):
        soup = BeautifulSoup(html, "html.parser")
        links = set()
        for a in soup.find_all("a", href=True):
            href = urljoin(page_url, a["href"])
            if self.is_valid_url(href):
                links.add(href.split("#")[0])
        return links


class Crawler:
    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.parsed_base = urlparse(self.base_url)
        self.domain = self.parsed_base.netloc
        self.scheme = self.parsed_base.scheme
        self.visited = set()
        self.queue = asyncio.Queue()
        self.parser = Parser(self.domain)

    async def fetch(self, session, url):
        try:
            async with session.get(url, timeout=10) as response:
                if response.status == 200 and "text/html" in response.headers.get("Content-Type", ""):
                    return await response.text()
        except (asyncio.TimeoutError, ClientError):
            return None
        return None

    async def process_page(self, session: ClientSession, url: str):
        if url in self.visited:
            return
        self.visited.add(url)

        html = await self.fetch(session, url)
        if not html:
            return

        links = self.parser.extract_links(html, url)

        print(f"\nPage: {url}")
        for link in links:
            print(f"  -> {link}")

        for link in links:
            if link not in self.visited:
                await self.queue.put(link)

    async def worker(self, session: ClientSession):
        while True:
            url = await self.queue.get()
            try:
                await self.process_page(session, url)
            finally:
                self.queue.task_done()

    async def crawl(self):
        async with aiohttp.ClientSession() as session:
            await self.queue.put(self.base_url)

            tasks = [asyncio.create_task(self.worker(session)) for _ in range(10)]

            await self.queue.join()

            for task in tasks:
                task.cancel()


def main():
    parser = argparse.ArgumentParser(description="Zego Web Crawler")
    parser.add_argument("url", help="Base URL to crawl")
    args = parser.parse_args()

    crawler = Crawler(args.url)
    asyncio.run(crawler.crawl())


if __name__ == "__main__":
    main()
