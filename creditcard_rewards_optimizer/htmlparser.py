import re
from bs4 import BeautifulSoup, NavigableString, Tag


class GenericHTMLParser:

    REMOVE_SELECTORS = [
        "header",
        "footer",
        "nav",
        "aside",
        "script",
        "style",
        "noscript",
        ".breadcrumb",
        ".breadcrumbs",
        ".cookie-banner",
        ".cookie",
        ".navbar",
        ".menu",
        ".mega-menu",
        ".search",
        ".search-box",
    ]

    HEADING_CLASSES = [
        "title",
        "heading",
        "header",
        "section-title",
        "sectionheading",
        "accordion-title",
        "accordion-header",
        "tab-title",
        "card-title",
        "feature-title",
        "hero-title",
        "hero-heading",
    ]

    CARD_CLASSES = [
        "card",
        "tile",
        "feature",
        "benefit",
        "offer",
        "box",
        "panel",
        "accordion",
    ]

    def __init__(self, html: str):
        self.soup = BeautifulSoup(html, "html.parser")
        self.markdown = []

    ####################################################################
    # CLEANUP
    ####################################################################

    def remove_boilerplate(self):
        for selector in self.REMOVE_SELECTORS:
            for tag in self.soup.select(selector):
                tag.decompose()

    ####################################################################
    # HEADING DETECTION
    ####################################################################

    def heading_level(self, tag: Tag):
        if tag.name == "h1":
            return 1
        if tag.name == "h2":
            return 2
        if tag.name == "h3":
            return 3
        if tag.name == "h4":
            return 4
        cls = " ".join(tag.get("class", [])).lower()
        if any(x in cls for x in self.HEADING_CLASSES):
            return 2
        if tag.name == "button":
            return 3
        text = tag.get_text(" ", strip=True)
        if len(text) < 60 and tag.find(["p", "ul", "table"]):
            return 2
        return None

    ####################################################################
    # TABLE
    ####################################################################

    def parse_table(self, table):
        rows = []
        for tr in table.find_all("tr"):
            row = [
                td.get_text(" ", strip=True)
                for td in tr.find_all(["th", "td"])
            ]
            if row:
                rows.append(row)
        if not rows:
            return
        self.markdown.append("")
        self.markdown.append("| " + " | ".join(rows[0]) + " |")
        self.markdown.append("| " + " | ".join(["---"] * len(rows[0])) + " |")
        for row in rows[1:]:
            self.markdown.append(
                "| " + " | ".join(row) + " |"
            )
        self.markdown.append("")

    ####################################################################
    # LIST
    ####################################################################

    def parse_list(self, ul):
        for li in ul.find_all("li", recursive=False):
            text = li.get_text(" ", strip=True)
            if text:
                self.markdown.append(f"- {text}")
        self.markdown.append("")

    ####################################################################
    # CARD
    ####################################################################

    def parse_card(self, tag):
        cls = " ".join(tag.get("class", [])).lower()
        if not any(x in cls for x in self.CARD_CLASSES):
            return False
        title = None
        for child in tag.find_all(["h1", "h2", "h3", "h4"]):
            title = child.get_text(" ", strip=True)
            break
        if title:
            self.markdown.append(f"\n### {title}\n")
        for p in tag.find_all("p"):
            txt = p.get_text(" ", strip=True)
            if txt:
                self.markdown.append(txt)
        return True

    ####################################################################
    # MAIN
    ####################################################################

    def parse(self):
        self.remove_boilerplate()
        root = self.soup.find("main")
        if root is None:
            root = self.soup.body
        for tag in root.descendants:
            if isinstance(tag, NavigableString):
                continue
            if not isinstance(tag, Tag):
                continue
            level = self.heading_level(tag)
            if level:
                text = tag.get_text(" ", strip=True)
                if text:
                    self.markdown.append(
                        "\n" + "#" * level + " " + text + "\n"
                    )
                continue
            if tag.name == "table":
                self.parse_table(tag)
                continue
            if tag.name == "ul":
                self.parse_list(tag)
                continue
            if self.parse_card(tag):
                continue
            if tag.name == "p":
                txt = tag.get_text(" ", strip=True)
                if txt:
                    self.markdown.append(txt)
        md = "\n".join(self.markdown)
        md = re.sub(r"\n{3,}", "\n\n", md)
        return md