"""Парсер для веб-страниц."""

from typing import Dict, Any, List, Optional
from bs4 import BeautifulSoup
import requests
from .base_parser import BaseParser


class WebParser(BaseParser):
    """Парсер для веб-страниц с правилами гимнастики."""

    def __init__(self, source_name: str = "Web"):
        super().__init__(source_name)
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })

    def fetch_and_parse(self, url: str) -> Dict[str, Any]:
        """
        Загрузка и парсинг веб-страницы.

        Args:
            url: URL страницы

        Returns:
            Структурированные данные
        """
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            response.encoding = response.apparent_encoding

            soup = BeautifulSoup(response.text, 'lxml')

            metadata = self.extract_metadata(soup)
            content = self.parse(soup)

            return {
                "url": url,
                "metadata": metadata,
                "content": content,
                "status_code": response.status_code
            }

        except Exception as e:
            self.logger.error(f"Ошибка при загрузке {url}: {e}")
            raise

    def parse(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """
        Парсинг HTML контента.

        Args:
            soup: BeautifulSoup объект

        Returns:
            Структурированные данные
        """
        # Удаление ненужных элементов
        for element in soup(['script', 'style', 'nav', 'footer', 'header']):
            element.decompose()

        # Извлечение основного контента
        main_content = self._extract_main_content(soup)
        links = self._extract_links(soup)
        documents = self._extract_documents(soup)

        return {
            "text": main_content,
            "links": links,
            "documents": documents
        }

    def extract_metadata(self, soup: BeautifulSoup) -> Dict[str, Any]:
        """
        Извлечение метаданных страницы.

        Args:
            soup: BeautifulSoup объект

        Returns:
            Метаданные
        """
        metadata = {
            "title": "",
            "description": "",
            "keywords": "",
            "author": "",
            "language": ""
        }

        # Заголовок
        if soup.title:
            metadata["title"] = soup.title.string

        # Мета-теги
        meta_tags = {
            "description": ["name", "description"],
            "keywords": ["name", "keywords"],
            "author": ["name", "author"],
            "language": ["http-equiv", "content-language"]
        }

        for key, (attr_name, attr_value) in meta_tags.items():
            tag = soup.find("meta", {attr_name: attr_value})
            if tag and tag.get("content"):
                metadata[key] = tag["content"]

        return metadata

    def _extract_main_content(self, soup: BeautifulSoup) -> str:
        """
        Извлечение основного текстового контента.

        Args:
            soup: BeautifulSoup объект

        Returns:
            Текст страницы
        """
        # Поиск основного контента по различным селекторам
        main_selectors = [
            'main',
            'article',
            '[role="main"]',
            '.content',
            '#content',
            '.main-content'
        ]

        for selector in main_selectors:
            main = soup.select_one(selector)
            if main:
                return self.normalize_text(main.get_text())

        # Если не нашли, берём body
        body = soup.find('body')
        if body:
            return self.normalize_text(body.get_text())

        return ""

    def _extract_links(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """
        Извлечение всех ссылок на странице.

        Args:
            soup: BeautifulSoup объект

        Returns:
            Список ссылок
        """
        links = []

        for link in soup.find_all('a', href=True):
            href = link['href']
            text = self.normalize_text(link.get_text())

            links.append({
                "url": href,
                "text": text
            })

        return links

    def _extract_documents(self, soup: BeautifulSoup) -> List[Dict[str, str]]:
        """
        Извлечение ссылок на документы (PDF, DOC, XLS и т.д.).

        Args:
            soup: BeautifulSoup объект

        Returns:
            Список документов
        """
        documents = []
        doc_extensions = ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx']

        for link in soup.find_all('a', href=True):
            href = link['href'].lower()

            if any(href.endswith(ext) for ext in doc_extensions):
                documents.append({
                    "url": link['href'],
                    "text": self.normalize_text(link.get_text()),
                    "type": href.split('.')[-1].upper()
                })

        return documents
