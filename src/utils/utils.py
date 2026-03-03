
def show_posts_stats(post):
    print("#" * 6, "stats", "#" * 7)
    print("- views =", post.get("views"))
    print("- reposts =", post.get("reposts"))
    print("- likes =", post.get("likes"))
    print("- comments =", post.get("comments"))
    print("#" * 20)