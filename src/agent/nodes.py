import logging
from src.agent.state import State
from src.parsers.info import get_group_info
from src.parsers.posts import get_group_posts
from src.parsers.habr import get_habr_article
from src.utils.url import search_url, detect_url, classify_url

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

def get_group_info_node(state: State):
    logging.info("GET_GROUP_INFO: Starting node...")
    if state.get("group_id"):
        group_info = get_group_info(state.get("group_id"))
        logging.info("GET_GROUP_INFO: Success")
        return {
            "group_info": group_info
        }
    else:
        raise ValueError("Передайте group_id")


def get_group_posts_node(state: State):
    logging.info("GET_GROUP_POSTS: Starting node...")
    if state.get("group_info"):
        group_info = state.get("group_info")
        group_id = group_info.get("id")
        group_posts = get_group_posts(group_id)
        logging.info("GET_GROUP_POSTS: Success")
        return {
            "group_posts": group_posts
        }
    else:
        logging.ERROR("GET_GROUP_POSTS: group_info не найден в состоянии")
        raise ValueError("group_info не найден в состоянии")

def get_the_best_post(state: State):
    logging.info("GET_THE_BEST_POST: Starting node...")
    posts = state.get("group_posts")
    best_post = sorted(posts,key=lambda x: x["likes"], reverse=True)[0]
    logging.info("GET_THE_BEST_POST: Success")
    return {
        "best_post": best_post
    }

def detect_url_node(state: State):
    logging.info("DETECT_URL: Starting node...")
    text = state.get("best_post").get("text")
    has_url = detect_url(text)
    logging.info(f"DETECT_URL: Has url={has_url}")
    logging.info(f"DETECT_URL: Success")
    return {
        "has_url": has_url
    }

def search_url_node(state: State):
    logging.info("SEARCH_URL: Starting ...")
    text = state.get("best_post").get("text")
    urls_list = search_url(text)
    logging.info(f"SEARCH_URL: Searched {len(urls_list)} urls")
    logging.info(f"SEARCH_URL: Success")
    return {
        "urls_list": urls_list
    }

def classify_url_node(state: State):
    logging.info("CLASSIFY URL: Starting...")
    is_habr_article = classify_url(state.get("urls_list")[0])
    logging.info(f"CLASSIFY URL: Is habr article={is_habr_article}")
    logging.info("CLASSIFY URL: Success")
    return {
        "is_habr_article": is_habr_article
    }

def get_habr_article_node(state: State):
    logging.info("GET_HABR_ARTICLE: Starting...")
    habr_best_article = get_habr_article(state.get("urls_list")[0])
    logging.info("GET_HABR_ARTICLE: Success")
    return {
        "habr_best_article": habr_best_article
    }

    