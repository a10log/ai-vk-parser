import os
import json
import requests
import random
import time
from .info import get_group_info


URL = "https://api.vk.com/method/wall.get"

def get_group_posts(
    group_id: str | int, 
    count: int = 100, 
    max_posts: int = 300,
) -> list[dict]:

    def data_filter(data: dict) -> dict:
        filtered_data = []
        for post_data in data:
            pictures = []
            for attachment in post_data["attachments"]:
                
                if "image" in attachment.keys():
                    pictures.append(attachment["image"]["sizes"][-1]["url"])
                elif "photo" in attachment.keys():
                    pictures.append(attachment["photo"]["sizes"][-1]["url"])
                
            filtered_data.append(
                {
                    "text": post_data["text"],
                    "views": post_data["views"]["count"],
                    "reposts": post_data["reposts"]["count"],
                    "likes": post_data["likes"]["count"],
                    "comments": post_data["comments"]["count"],
                    "pictures": pictures
                }
            )
        
        return filtered_data
           
    group_id = get_group_info(group_id).get("id")
    owner_id = f"-{group_id}"

    offset = 0
    posts_count = 0
    all_data = []

    while offset < max_posts:
        params = {
            'owner_id': owner_id,
            'count': min(count, 100),
            'offset': offset,
            'extended': 1,
            'access_token': os.environ["VK_API_TOKEN"],
            'v': '5.199'
        }
        response = requests.get(
            URL,
            params=params
        )
        response_json = json.loads(response.content)
        data = response_json["response"]["items"]

        filtered_data = data_filter(data)
        all_data.extend(filtered_data)

        offset += len(filtered_data)
        time.sleep(random.uniform(0.2, 2))
       
    return all_data

__all__ = ["get_group_posts"]
  
    
    
    