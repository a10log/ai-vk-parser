# Агент для парсинга постов в группах ВК

В рамках данного репозитория реализован базовый каркас AI Агента, для парсинга постов в группах ВК. В текущей реализации агент получает **group_id** - идентификатор группы вк. Например: **url** = *https://vk.com/mashinnoe_obuchenie_ai_big_data* -> **group_id** = *mashinnoe_obuchenie_ai_big_data*. Далее Агент получает последнии 300 постов сообщества. Находит лучший пост по количеству лайков. Если есть ссылка на внешние источники, то пытается определить, может ли получить информацию из внешнего источника (в текущей реализации может получать информацию только с *https://habr.com*). Если может, то так же получает дополнительную информацию из внешнего источника. Ниже можно посмотреть на Граф.

- Для парсинга ВК, потребуется официальный [API ключ](https://dev.vk.com/ru/reference)
- Для LLM используется бесплатное serverless решение с сайта [hugginface](https://huggingface.co). В личном кабинете требуется сформировать  [API ключ](https://huggingface.co/settings/tokens). Токен должен быть типа **Fine-grained** с галочкой  напротив **Make calls to Inference Providers**

## Структура проекта

```
.
├── README.md
├── images                   # Изображения/графики
│   └── graph.png
├── main.ipynb               # Ноутбук с демонстрацией агента
├── pyproject.toml           # Файл с зависимостями
├── src
│   ├── agent
│   │   ├── graph.py         # Формирование графа
│   │   ├── nodes.py         # Определение нод
│   │   └── state.py         # Определение состояния графа
│   ├── parsers
│   │   ├── habr.py          # Парсер страниц со статьями с https://habr.com
│   │   ├── info.py          # Парсер информации группы ВК
│   │   └── posts.py         # Парсер постов группы ВК
│   ├── tools                # Здесь могут быть tools для агента
│   └── utils
│       ├── chat_model.py    # LLM модель
│       ├── image.py         # Визуализация картинок
│       ├── url.py           # Работа с URL
│       └── utils.py         # Дополнительные инструменты
└── tests                    # Здесь могут быть тесты

```
## Установка

```bash
    python -m pip install --upgrade pip
    python -m pip install uv
    uv sync
    source ./.venv/bin/activate
    jupyter lab
```

В ноутбуке [main.ipynb](main.ipynb) приведен пример запуска агента. Для того чтобы запустить агента, требуется создать переменные в виртуальном окружени .env:
- **VK_API_TOKEN** - персональный токен для API VK
- **HUGGINGFACEHUB_API_TOKEN** - токен доступа для вызова serverless моделей в huggiface

## Граф

<div align="center">
  <img src="images/graph.png" alt="Граф агента">
</div>



