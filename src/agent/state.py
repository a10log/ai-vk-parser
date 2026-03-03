from typing import TypedDict, List, Dict, Any, Optional

class State(TypedDict):
    group_id: Optional[str]
    group_info: Optional[Dict[str, Any]]
    group_posts: Optional[List[Dict[str, Any]]]
    best_post: Optional[Dict[str, Any]]
    url_flag: Optional[bool]
    urls_list: Optional[list[str]]
    is_habr_article: Optional[bool]
    habr_best_article: Optional[Dict[str, Any]]