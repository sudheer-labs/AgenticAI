from bs4 import BeautifulSoup


class HTMLCleaner:

    REMOVE_TAGS = [
        "script",
        "style",
        "svg",
        "iframe",
        "noscript",
        "form",
        "button",
        "footer",
        "header",
        "nav",
        "aside",
    ]

    REMOVE_SELECTORS = [
        ".cookie",
        ".cookies",
        ".breadcrumb",
        ".breadcrumbs",
        ".popup",
        ".modal",
        ".newsletter",
        ".social",
        ".advertisement",
    ]

    def clean(self, html: str) -> BeautifulSoup:
        print(f"Cleaning HTML content (length: {len(html)} characters)")
        soup = BeautifulSoup(html, "lxml")

        for tag in self.REMOVE_TAGS:
            for item in soup.find_all(tag):
                item.decompose()

        for selector in self.REMOVE_SELECTORS:
            for item in soup.select(selector):
                item.decompose()
        print(f"Cleaned HTML content (length: {len(soup.prettify())} characters)")
        return soup