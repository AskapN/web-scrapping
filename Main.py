import requests
import bs4
from fake_headers import Headers

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
headers = Headers(browser='chrome', os='win').generate()

response = requests.get('https://habr.com/ru/feed/', headers=headers)
soup = bs4.BeautifulSoup(response.text, features='lxml')
articles_list = soup.select('article')

for article in articles_list:
    post = article.get_text().lower().strip().split()
    if any(keyword.lower() in post for keyword in KEYWORDS):
        data = article.select_one('time')['title']
        title = article.find('h2').get_text().strip()
        link = 'https://habr.com' + article.find('h2').find('a')['href']
        result = f'{data[:9]} – {title} – {link}'
        print(result)