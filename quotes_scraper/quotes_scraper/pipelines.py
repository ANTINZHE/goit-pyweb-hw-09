import json
from .items import QuoteItem, AuthorItem


class QuotesPipeline:

    def open_spider(self, spider):
        self.quotes_file = open("quotes.json", "w", encoding="utf-8")
        self.authors_file = open("authors.json", "w", encoding="utf-8")

        self.quotes_file.write("[\n")
        self.authors_file.write("[\n")

        self.first_quote = True
        self.first_author = True

    def close_spider(self, spider):
        self.quotes_file.write("\n]")
        self.authors_file.write("\n]")

        self.quotes_file.close()
        self.authors_file.close()

    def process_item(self, item, spider):
        if isinstance(item, QuoteItem):
            if not self.first_quote:
                self.quotes_file.write(",\n")
            json.dump(dict(item), self.quotes_file, ensure_ascii=False, indent=4)
            self.first_quote = False

        elif isinstance(item, AuthorItem):
            if not self.first_author:
                self.authors_file.write(",\n")
            json.dump(dict(item), self.authors_file, ensure_ascii=False, indent=4)
            self.first_author = False

        return item
