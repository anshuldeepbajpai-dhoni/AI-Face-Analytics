import webbrowser

PLAYLISTS = {

    "Happy":
    "https://open.spotify.com/search/happy%20hits",

    "Sad":
    "https://open.spotify.com/search/sad%20songs",

    "Neutral":
    "https://open.spotify.com/search/lofi",

    "Angry":
    "https://open.spotify.com/search/rock",

    "Fear":
    "https://open.spotify.com/search/calm%20music",

    "Disgust":
    "https://open.spotify.com/search/chill",

    "Surprise":
    "https://open.spotify.com/search/trending",

    "Contempt":
    "https://open.spotify.com/search/lofi"

}

def play_music(emotion):

    if emotion in PLAYLISTS:
        webbrowser.open(PLAYLISTS[emotion])