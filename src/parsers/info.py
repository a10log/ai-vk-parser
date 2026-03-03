import os
import json
import requests

URL = "https://api.vk.com/method/groups.getById"
FIELDS = ["id", "name", "city"]
COLUMNS_RESULT = ["id", "name", "screen_name", "photo_200"]


def get_group_info(group_id: str | int) -> dict:
    
    def data_filter(data: dict) -> dict:
        return {
            key: value for key, value in data.items() 
            if key in COLUMNS_RESULT
        }
    
    params = {
        'group_id': group_id,
        'fields': ','.join(FIELDS),
        'access_token': os.environ["VK_API_TOKEN"],
        'v': '5.199'
    }
    response = requests.get(URL, params=params)
    response_json = json.loads(response.content)
    data = response_json["response"]["groups"][0]
    return data_filter(data)
    
__all__ = ["get_group_info"]