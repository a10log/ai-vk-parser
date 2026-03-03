import json
import re
import ast

from langchain_core.prompts import PromptTemplate
from src.utils.chat_model import get_chat_model


def detect_url(text: str):
    chat_model = get_chat_model()
    prompt = PromptTemplate(
        input_variables="text",
        template="""
            Есть ли в данном тексте URL адреса? : {text}
            Ответь True если есть и False если Нет
            НЕ ПРИДУМЫВАЙ ЕСЛИ ТЫ НЕ НАШЕЛ ЯВНЫЙ URL
        """
    )

    chain = prompt | chat_model
    answer = chain.invoke({
        "text": text
    })
    return "true" == (answer.content).strip().lower()

def search_url(text: str):
    chat_model = get_chat_model()
    prompt = PromptTemplate(
        input_variables=["text"],
        template="""
            найди все ссылки в данном тексте: {text}
            Не добавляй ничего лишнего

            Формат ответа: список ссылок 
            Если ссылка одна то обверни ее в список []
            НЕ ДОБАВЛЯЙ НИЧЕГО ЛИШНЕГО. ТОЛЬКО СПИСОК URL
        """
    )

    chain = prompt | chat_model
    answer = chain.invoke({"text": text})
    
    return parse_urls_robust(answer)

def classify_url(url: str):
    chat_model = get_chat_model()
    prompt = PromptTemplate(
        input_variables=["url"],
        template="""
            Оносится ли данный {url} к сайту https://habr.com
            БУДЬ МАКСИМАЛЬНО ВНИМАТЕЛЬНЫМ. ДРУГИЕ САЙТЫ МЕНЯ НЕ ИНТЕРЕСУЮТ.
            Формат ответа: True/False
        """
    )

    chain = prompt | chat_model
    answer = chain.invoke({"url": url})
    return "true" == (answer.content).strip().lower()




def parse_urls_robust(response):
    """Робастный парсер URL из ответа модели"""
    
    # Получаем текст ответа
    if hasattr(response, 'content'):
        text = response.content
    else:
        text = str(response)
    
    text = text.strip()
    
    # Способ 1: Пробуем распарсить как JSON
    try:
        data = json.loads(text)
        if isinstance(data, list):
            return [url for url in data if isinstance(url, str)]
        elif isinstance(data, dict) and 'urls' in data:
            return data['urls']
    except:
        pass
    
    # Способ 2: Пробуем распарсить как Python-список
    try:
        data = ast.literal_eval(text)
        if isinstance(data, list):
            return [str(url) for url in data]
    except:
        pass
    
    # Способ 3: Ищем все URL через regex
    url_pattern = r'https?://[^\s\]\)"\']+'
    urls = re.findall(url_pattern, text)
    
    if urls:
        return urls
    
    # Способ 4: Если это одна строка-ссылка
    if text.startswith(('http://', 'https://')):
        return [text]
    
    # Ничего не нашли
    return []
    