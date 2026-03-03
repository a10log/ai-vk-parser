import requests
from bs4 import BeautifulSoup
from IPython.display import display, HTML

def extract_habr_article_content(html):
    soup = BeautifulSoup(html, 'html.parser')
  
    title_tag = soup.find('title')
    if title_tag:  
        title = title_tag.text.strip()

    else:
        title = "Статья без названия"
    
    article_body = soup.find('div', id='post-content-body')
    if not article_body:
        article_body = soup.find('div', class_='article-body')
    
    if not article_body:
        return f"<h1>{title}</h1>\n<p>Тело статьи не найдено</p>"
    
    for unwanted in article_body.find_all(['script', 'style', 'ins']):
        unwanted.decompose()
    
    result = f"<h1>{title}</h1>\n" + str(article_body)
    return result

def get_habr_article(url: str):
    response = requests.get(url)
    html_content = extract_habr_article_content(response.text)
    return html_content

__all__ = ["get_habr_article"]