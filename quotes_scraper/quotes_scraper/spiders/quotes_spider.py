import scrapy
from ..items import QuoteItem, AuthorItem


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ["http://quotes.toscrape.com"]

    def parse(self, response):
        for quote in response.css(".quote"):
            item = QuoteItem()
            item["quote"] = quote.css(".text::text").get()
            item["author"] = quote.css(".author::text").get()
            item["tags"] = quote.css(".tag::text").getall()

            # надсилаємо цитату
            yield item

            # отримуємо посилання на сторінку автора
            author_url = response.urljoin(
                quote.css("span a::attr(href)").get()
            )
            yield scrapy.Request(author_url, callback=self.parse_author)

        # Переходимо на наступну сторінку
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_author(self, response):
        item = AuthorItem()

        item["name"] = response.css("h3.author-title::text").get().strip()
        item["born_date"] = response.css(".author-born-date::text").get()
        item["born_location"] = response.css(".author-born-location::text").get()
        item["description"] = response.css(".author-description::text").get().strip()

        yield item
