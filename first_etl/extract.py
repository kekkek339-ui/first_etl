import requests

BASE_URL = 'https://fakestoreapi.com/products'

def extract_data():
    url = BASE_URL
    response = requests.get(url)
    content = response.json()
    #print(content)
    print('Data extracted')
    return content

