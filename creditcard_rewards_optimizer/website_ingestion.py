import asyncio
import json
from pathlib import Path

from crawl4ai import (
    AsyncWebCrawler,
    BrowserConfig,
    CrawlerRunConfig,
)

from htmlparser import GenericHTMLParser

# Number of parallel browsers
MAX_WORKERS = 3

browser_config = BrowserConfig(
    headless=True,
    verbose=True,
)

run_config = CrawlerRunConfig(
    wait_until="domcontentloaded",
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


async def crawl_card(
    crawler: AsyncWebCrawler,
    card_name: str,
    url: str,
    output_dir: str,
):
    print(f"Starting: {card_name}")

    try:
        result = await asyncio.wait_for(
            crawler.arun(
                url=url,
                config=run_config,
            ),
            timeout=90,
        )
    except asyncio.TimeoutError:
        print(f"[TIMEOUT] {card_name}")
        return
    except Exception as e:
        print(f"[ERROR] {card_name}: {e}")
        return

    if not result.success:
        print(f"[FAILED] {card_name}")
        print(result.error_message)
        return

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    filename = (
        card_name.lower()
        .replace(" ", "_")
        .replace("/", "_")
        .replace("-", "_")
    ) + ".html"

    with open(output_path / filename, "w", encoding="utf-8") as f:
        f.write(result.html)

    parser = GenericHTMLParser(result.html)
    markdown = parser.parse()

    filename = (
        card_name.lower()
        .replace(" ", "_")
        .replace("/", "_")
        .replace("-", "_")
    ) + ".md"

    

    with open(output_path / filename, "w", encoding="utf-8") as f:
        f.write(markdown)

    print(f"[SAVED] {filename}")


async def worker(worker_id: int, queue: asyncio.Queue):

    print(f"Worker-{worker_id} started")

    async with AsyncWebCrawler(config=browser_config) as crawler:

        while True:

            item = await queue.get()

            if item is None:
                queue.task_done()
                break

            bank, card = item

            try:
                await crawl_card(
                    crawler=crawler,
                    card_name=card["card_name"],
                    url=card["card_link"],
                    output_dir=f"./creditcard_rewards_optimizer/data/{bank}",
                )
            except Exception as e:
                print(f"Worker-{worker_id} error: {e}")

            queue.task_done()

    print(f"Worker-{worker_id} finished")


async def main():

    with open(
        "./creditcard_rewards_optimizer/datasource/cardlinks.json",
        "r",
        encoding="utf-8",
    ) as f:
        card_data = json.load(f)

    queue = asyncio.Queue()

    # Add all cards to queue
    total = 0

    for bank, cards in card_data.items():
        print(f"Adding {len(cards)} {bank} cards")

        for card in cards:
            await queue.put((bank, card))
            total += 1

    print(f"\nTotal cards to crawl: {total}\n")

    # Start workers
    workers = [
        asyncio.create_task(worker(i + 1, queue))
        for i in range(MAX_WORKERS)
    ]

    # Wait until all tasks are processed
    await queue.join()

    # Stop workers
    for _ in workers:
        await queue.put(None)

    await asyncio.gather(*workers)

    print("\nAll cards processed.")


if __name__ == "__main__":
    asyncio.run(main())