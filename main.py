from src.tools.tools import web_search, scrap_url

# result =  web_search("Latest news on ai research")
# result =  scrap_url(" https://news.mit.edu/topic/artificial-intelligence2")

result = web_search.invoke("Latest news on ai research")
result = scrap_url.invoke("Latest news on ai research")

print(result)
