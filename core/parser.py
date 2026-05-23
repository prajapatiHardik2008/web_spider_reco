import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse

def extract_connections(target_url):
    try:
        headers = {
            'user-agent': "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(target_url, headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching the URL: {e}")
    
    soup = BeautifulSoup(response.text, 'html.parser')
    connections = {
        'scripts' : set(),
        'css' : set() , 
        'images / midia' : set() ,
        'External Links' : set()
    }
    # soup scan Js files 
    for script in soup.find_all('script', src=True):
        domain = urlparse(script['src']).netloc
        if domain and domain != urlparse(target_url).netloc:
            connections['scripts'].add(script['src'])
    # soup scan css files
    for Css_links in soup.find_all('link' , rel="stylesheet" , href = True):
        domain = urlparse(Css_links['href']).netloc
        if domain and domain != urlparse(target_url).netloc:
            connections['css'].add(Css_links['href'])
    # soup scan images and midia files
    for img in soup.find_all('img' , src=True):
        domain = urlparse(img['src']).netloc
        if domain and domain != urlparse(target_url).netloc:
            connections['images / midia'].add(img['src'])
    # soup scan external links
    for link in soup.find_all('a', href=True):
        domain = urlparse(link['href']).netloc
        if domain and domain != urlparse(target_url).netloc:
            connections['External Links'].add(link['href'])
    return connections , None 


    

