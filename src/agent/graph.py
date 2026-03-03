from langgraph.graph import StateGraph, START, END
from src.agent.state import State
from src.agent.nodes import (
    get_group_info_node,
    get_group_posts_node,
    get_the_best_post,
    detect_url_node,
    search_url_node,
    classify_url_node,
    get_habr_article_node
)

graph = StateGraph(State)

# Добавляем узлы
graph.add_node("get_group_info_node", get_group_info_node)
graph.add_node("get_group_posts_node", get_group_posts_node)
graph.add_node("get_the_best_post", get_the_best_post)
graph.add_node("detect_url_node", detect_url_node)
graph.add_node("search_url_node", search_url_node)
graph.add_node("classify_url_node", classify_url_node)
graph.add_node("get_habr_article_node", get_habr_article_node)

# Последовательные рёбра
graph.add_edge(START, "get_group_info_node")
graph.add_edge("get_group_info_node", "get_group_posts_node")
graph.add_edge("get_group_posts_node", "get_the_best_post")
graph.add_edge("get_the_best_post", "detect_url_node")

# Условное ребро из detect_url_node
graph.add_conditional_edges(
    "detect_url_node", 
    lambda state: "search_url_node" if state.get("has_url") else END,
    {
        "search_url_node": "search_url_node", 
        END: END
    }
)

# Ребро из search_url_node в classify_url_node (ТОЛЬКО если есть URL)
graph.add_edge("search_url_node", "classify_url_node")

# Условное ребро из classify_url_node
graph.add_conditional_edges(
    "classify_url_node", 
    lambda state: "get_habr_article_node" if state.get("is_habr_article") else END,
    {
        "get_habr_article_node": "get_habr_article_node", 
        END: END
    }
)


graph.add_edge("get_habr_article_node", END)

app = graph.compile()