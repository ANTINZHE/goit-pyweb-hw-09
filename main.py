from scrapy.crawler import CrawlerProcess
from quotes_scraper.quotes_scraper.spiders.quotes_spider import QuotesSpider


def run():
    process = CrawlerProcess(settings={
        "LOG_LEVEL": "ERROR",
        "ITEM_PIPELINES": {
            "quotes_scraper.quotes_scraper.pipelines.QuotesPipeline": 300,
        }
    })
    process.crawl(QuotesSpider)
    process.start()


if __name__ == "__main__":
    run()
