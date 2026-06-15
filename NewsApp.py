import requests

API_KEY = '65a6d6138ac84c0c8102a8941c1a2070'
    
def get_news(name,from_date,API_KEY):
    api = f'https://newsapi.org/v2/everything?q={name}&from={from_date}&sortBy=publishedAt&apiKey={API_KEY}'
    r = requests.get(api)
    data = r.json()
    articles = data['articles']
    
    sources = []
    
    for article in articles:
        sources.append(article['source'])
        
    return sources

sources = get_news("tesla","2026-05-15",API_KEY)

print(sources)
# for source in sources:
#     print(source)
    
     



