import asyncio
from parser.downloader import HTMLDownloader
from parser.cleaner import HTMLCleaner
from parser.semantic_parser import SemanticHTMLParser
import json


async def main():

    with open("./creditcard_rewards_optimizer/datasource/cardlinks.json", "r", encoding="utf-8") as f:
        cards = json.load(f)

    # url = "https://www.axis.bank.in/cards/credit-card/axis-bank-atlas-credit-card"
    # bank = "Axis"

    for bank, card_list in cards.items():
        for card in card_list:
            print("#" * 80)
            url = card["card_link"]
            bank = card["card_name"]
            
            print(f"Processing {bank} - {url}")

            html = await HTMLDownloader.website_crawler(
                card_name=bank,
                url=url,
                output_dir=f"./creditcard_rewards_optimizer/data/{bank}"
            )

            cleaner = HTMLCleaner()
            soup = cleaner.clean(html)

            parser = SemanticHTMLParser()
            blocks = parser.parse(soup)

            for block in blocks:
                print("=" * 80)
                print(f"Title: {block.title}")
                print(f"Text: {block.text}")
                print(f"Bullet Points: {block.bullet_points}")
                print(f"Tables: {block.tables}")
            print("#" * 80)

if __name__ == "__main__":
    asyncio.run(main())