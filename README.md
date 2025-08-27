# Zego Web Crawler

## Project Structure

```
project/
├── crawler.py           # Main crawler and parser classes, with CLI entrypoint
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
├── test_parser.py       # Unit tests for parser
└── test_crawler.py      # Unit tests for crawler
```

## Requirements

* Python 3.10.7+
* Docker (optional but preferable)
* Dependencies (listed in `requirements.txt`):

  * aiohttp
  * beautifulsoup4
  * pytest
  * pytest-asyncio

## Running with Docker

### Build the Docker image

```bash
docker build -t webcrawler .
```

### Run the crawler in Docker

```bash
docker run --rm webcrawler https://www.zego.com
```

### Run unit tests in Docker

```bash
docker run --rm --entrypoint pytest webcrawler -v
```

## Run Locally

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the crawler:

```bash
python crawler.py <BASE_URL>
```

Example:

```bash
python crawler.py https://www.zego.com
```

## Run Tests Locally

```bash
pytest -v
```

## Notes
1. Tools used - VS Code
2. Tools used to become familiar with the subject - Although I have used asyncio (and kotlin coroutines) in the past. They have been about launching coroutines and then awating them to get the results. As such for this task I had to refresh my knowledge of the asyncio module.
3. Interactive AI tools used to produce code - I fed the prompt to claude code and it generated a few functions (crawl, fetch and worker) to achieve the task. The initial code suggested was not modular enough as the worker function was doing the crawling and parsing both. So I separeted out the the crawling and parsing logic so that it becomes easier to test. It also suggested using semaphores and passing the number of workers are a command line argument but I decided to hard it the count to 10 for this task. While it suggested using locks to make sure 2 workers do not pick the same url I decided against it in the interest of time.
4. Things I did not know before - that there exists a robots.txt that defines what can be crawled on the site and the LLM did suggest parsing and respecting this file. But adding that made the code to complex for the given task at hand.
5. Extending the project - this could involve extending the project to a full fledged web app (using Flask most probably) and divide craawling into multiple tasks that would be put on a queue and workers consuming those tasks. This would also mean adding robust and comprehensive error handling which the code lacks as of now..
