import sys
import requests
from bs4 import BeautifulSoup
import logging


# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def get_soup(url: str) -> BeautifulSoup | None:
    """
    Получает HTML-страницу и возвращает объект BeautifulSoup.
    
    Args:
        url: URL страницы для парсинга
        
    Returns:
        Объект BeautifulSoup или None при ошибке
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, 'html.parser')
    except requests.exceptions.RequestException as e:
        logger.error(f"Ошибка при запросе страницы {url}: {e}")
        return None
    except Exception as e:
        logger.error(f"Неожиданная ошибка при обработке страницы {url}: {e}")
        return None

def parse_full_page():
    """Парсит страницу целиком и выводит всю информацию в консоль."""
    url = 'https://automarine.ru/eng/index.html'
    soup = get_soup(url)
    
    if soup is None:
        return
    
    print(soup.prettify())

def parse_about_us_tags():
    """Парсит все теги с id 'about_us' через цикл for."""
    url = 'https://automarine.ru/eng/index.html'
    soup = get_soup(url)
    
    if soup is None:
        return
    
    about_us_tags = soup.find_all(id='about_us')
    
    if not about_us_tags:
        print("Теги с id='about_us' не найдены.")
        return
    
    print("Теги с id='about_us':")
    for tag in about_us_tags:
        print(f"Тег: {tag.name}")
        print(f"Содержимое: {tag.get_text(strip=True)}")
        print(f"Атрибуты: {dict(tag.attrs)}")
        print("-" * 30)

def parse_headers_and_spans():
    """Парсит заголовки 2 и 3 уровня и все span со страницы."""
    url = 'https://automarine.ru/eng/index.html'
    soup = get_soup(url)
    
    if soup is None:
        return
    
    # Парсим заголовки 2 и 3 уровня (h2 и h3)
    headers = soup.find_all(['h2', 'h3'])
    
    if headers:
        print("Заголовки 2 и 3 уровня:")
        for header in headers:
            print(f"Уровень: {header.name}")
            print(f"Текст: {header.get_text(strip=True)}")
            print(f"Атрибуты: {dict(header.attrs)}")
            print("-" * 30)
    else:
        print("Заголовки h2 и h3 не найдены.")
    
    
    # Парсим все теги span
    spans = soup.find_all('span')
    
    if spans:
        print("Все теги span:")
        for span in spans:
            print(f"Содержимое: {span.get_text(strip=True)}")
            print(f"Атрибуты: {dict(span.attrs)}")
            print("-" * 30)
    else:
        print("Теги span не найдены.")

# Пример вызова функций
if __name__ == "__main__":
    print("1. Парсинг всей страницы:")
    parse_full_page()
    print("\n" + "="*50 + "\n")
    
    print("2. Парсинг тегов с id 'about_us':")
    parse_about_us_tags()
    print("\n" + "="*50 + "\n")
    
    print("3. Парсинг заголовков и span:")
    parse_headers_and_spans()



