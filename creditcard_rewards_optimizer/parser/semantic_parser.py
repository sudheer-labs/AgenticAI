from bs4 import Tag
from .models import SemanticBlock
class SemanticHTMLParser:
    HEADINGS = {
        "h1": 1,
        "h2": 2,
        "h3": 3,
        "h4": 4,
        "h5": 5,
        "h6": 6,
    }
    TABLE_KEYWORDS = {
        "table",
        "grid",
        "row",
        "rows",
        "column",
        "columns",
        "cell",
        "benefit-table",
        "comparison",
        "compare",
        "charges",
        "fees",
        "reward",
    }
    CARD_KEYWORDS = {
        "card",
        "tile",
        "feature",
        "benefit",
        "offer",
    }
    ACCORDION_KEYWORDS = {
        "accordion",
        "collapse",
        "expand",
        "panel",
    }
    def parse(self, soup):
        root = self._find_main_content(soup)
        blocks = []
        current = None
        for node in root.descendants:
            if not isinstance(node, Tag):
                continue
            # ----------------------------
            # Heading
            # ----------------------------
            if node.name in self.HEADINGS:
                if current:
                    blocks.append(current)
                current = SemanticBlock(
                    title=node.get_text(" ", strip=True),
                    level=self.HEADINGS[node.name],
                    text=""
                )
                continue
            if current is None:
                continue
            # ----------------------------
            # Paragraph
            # ----------------------------
            if node.name == "p":
                text = self._clean_text(node.get_text(" ", strip=True))
                if text:
                    current.text += text + "\n"
            # ----------------------------
            # List
            # ----------------------------
            elif node.name == "li":
                text = self._clean_text(node.get_text(" ", strip=True))
                if text:
                    current.bullet_points.append(text)
            # ----------------------------
            # Tables
            # ----------------------------
            elif self._is_table_like(node):
                table = self._extract_table(node)
                if table:
                    current.tables.append(table)
            # ----------------------------
            # Cards
            # ----------------------------
            elif self._is_card(node):
                card = self._extract_card(node)
                if card:
                    current.bullet_points.extend(card)
            # ----------------------------
            # Accordions
            # ----------------------------
            elif self._is_accordion(node):
                accordion = self._extract_accordion(node)
                if accordion:
                    current.text += accordion + "\n"
        if current:
            blocks.append(current)
        print(f"Parsed {len(blocks)} semantic blocks from HTML content")
        return blocks
    # -----------------------------------------------------
    def _find_main_content(self, soup):
        selectors = [
            "main",
            "article",
            '[role="main"]',
            ".main",
            ".content",
            ".page-content",
            ".container",
        ]
        for selector in selectors:
            result = soup.select_one(selector)
            if result:
                return result
        return soup.body
    # -----------------------------------------------------
    def _is_table_like(self, node):
        if node.name == "table":
            return True
        role = node.get("role", "").lower()
        if role in {"table", "grid"}:
            return True
        classes = " ".join(node.get("class", [])).lower()
        if any(keyword in classes for keyword in self.TABLE_KEYWORDS):
            return True
        style = node.get("style", "").replace(" ", "").lower()
        if "display:grid" in style:
            return True
        if "display:flex" in style:
            children = node.find_all(recursive=False)
            if len(children) >= 2:
                return True
        return False
    # -----------------------------------------------------
    def _extract_table(self, node):
        rows = []
        # Native table
        if node.name == "table":
            for tr in node.find_all("tr"):
                row = []
                for td in tr.find_all(["th", "td"]):
                    text = self._clean_text(td.get_text(" ", strip=True))
                    if text:
                        row.append(text)
                if row:
                    rows.append(row)
            return rows
        # CSS Grid / Flexbox
        children = node.find_all(recursive=False)
        for child in children:
            row = []
            for cell in child.find_all(recursive=False):
                text = self._clean_text(cell.get_text(" ", strip=True))
                if text:
                    row.append(text)
            if row:
                rows.append(row)
        return rows
    # -----------------------------------------------------
    def _is_card(self, node):
        classes = " ".join(node.get("class", [])).lower()
        return any(keyword in classes for keyword in self.CARD_KEYWORDS)
    # -----------------------------------------------------
    def _extract_card(self, node):
        items = []
        text = self._clean_text(node.get_text(" ", strip=True))
        if text:
            items.append(text)
        return items
    # -----------------------------------------------------
    def _is_accordion(self, node):
        classes = " ".join(node.get("class", [])).lower()
        return any(keyword in classes for keyword in self.ACCORDION_KEYWORDS)
    # -----------------------------------------------------
    def _extract_accordion(self, node):
        return self._clean_text(node.get_text(" ", strip=True))
    # -----------------------------------------------------
    def _clean_text(self, text):
        return " ".join(text.split())