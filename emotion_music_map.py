from youtubesearchpython import VideosSearch

emotion_song_map = {
    "happy": "Happy upbeat Bollywood song 2024",
    "sad": "Heart touching sad song emotional",
    "angry": "High energy rock metal song",
    "fear": "Calm relaxing peaceful music",
    "disgust": "Motivational powerful anthem",
    "surprise": "Exciting EDM dance track",
    "neutral": "LoFi chill beats study music"
}

def get_song(emotion):
    """Get search query for emotion"""
    return emotion_song_map.get(emotion, "Relaxing music")

def search_youtube(emotion):
    """Search YouTube and return video URL, ID, and title"""
    query = get_song(emotion)
    try:
        videosSearch = VideosSearch(query, limit=1)
        result = videosSearch.result()
        if result['result']:
            video = result['result'][0]
            video_id = video['id']
            return {
                'url': video['link'],
                'id': video_id,
                'title': video['title'],
                'query': query
            }
    except Exception as e:
        print(f"YouTube search error: {e}")
    
    # Fallback
    return {
        'url': f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}",
        'id': None,
        'title': query,
        'query': query
    }
