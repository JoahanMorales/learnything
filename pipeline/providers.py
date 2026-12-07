"""Real providers behind the seams of contracts.py. Stub: written after its tests."""


class BraveSearch:
    def __init__(self, api_key, transport=None):
        pass

    def search(self, query, domains, lang, n):
        return []


class YouTubeVideos:
    def __init__(self, api_key, transport=None):
        pass

    def lookup(self, video_ids):
        return {}
