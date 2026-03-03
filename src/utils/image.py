import requests
from PIL import Image
from io import BytesIO

import matplotlib.pyplot as plt
from IPython.display import Image as IPImage, display

def show_image_from_url(url: str):
    try:
        response = requests.get(url, stream=True)
        response.raise_for_status() 

        img = Image.open(BytesIO(response.content))
    
        plt.figure(figsize=(8, 8))
        plt.imshow(img)
        plt.axis('off') 
        plt.title('Изображение по ссылке')
        plt.show()
    
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при загрузке изображения: {e}")
    except Exception as e:
        print(f"Ошибка при обработке изображения: {e}")