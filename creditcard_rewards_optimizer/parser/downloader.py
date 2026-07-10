from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig
import requests
import asyncio
from pathlib import Path

# from creditcard_rewards_optimizer.htmlparser import GenericHTMLParser


class HTMLDownloader:

    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 "
            "(Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/138.0 Safari/537.36"
        )
    }

    @staticmethod
    def download(url: str) -> str:

        response = requests.get(
            url,
            headers=HTMLDownloader.DEFAULT_HEADERS,
            timeout=30,
        )

        response.raise_for_status()
        print(f"Downloaded content from {url} (length: {len(response.text)} characters)")
        return response.text
    

    
    @staticmethod
    async def website_crawler(card_name: str, url: str, output_dir: str = "./creditcard_rewards_optimizer/data"):

        browser_config = BrowserConfig(
            headless=True,
            verbose=True,
        )

        run_config = CrawlerRunConfig(
            wait_until="networkidle",
            page_timeout=60000,
            css_selector="main",
            excluded_tags=[
                "header",
                "footer",
                "nav",
                "aside",
                "script",
                "style",
            ],
            remove_overlay_elements=True,
            process_iframes=False,
        )

        async with AsyncWebCrawler(config=browser_config) as crawler:

            result = await crawler.arun(
                url=url,
                config=run_config,
            )

        if not result.success:
            print(f"Failed: {card_name}")
            print(result.error_message)
            return

        # parser = GenericHTMLParser(result.html)
        # markdown = parser.parse()
        html = result.html
        # Create a safe filename
        filename = (
            card_name.lower()
            .replace(" ", "_")
            .replace("/", "_")
            .replace("-", "_")
        ) + ".html"

        Path(output_dir).mkdir(parents=True, exist_ok=True)

        with open(
            Path(output_dir) / filename,
            "w",
            encoding="utf-8",
        ) as f:
            f.write(html)

        print(f"Saved {filename}")
        return html