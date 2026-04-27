from youtubesearchpython import VideosSearch

def search_song(query):
    videosSearch = VideosSearch(query, limit = 1)
    result = videosSearch.result()
    if result['result']:
        return result['result'][0]['link'], result['result'][0]['title']
    return None, None

link, title = search_song("Happy upbeat Bollywood song")
print(f"Title: {title}")
print(f"Link: {link}")
