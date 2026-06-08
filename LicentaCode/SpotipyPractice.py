import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="01f7063040484f01809353781afb4e5e",
                                               client_secret="33348f550604476085efdd549656d82d",
                                               redirect_uri="http://127.0.0.1:8888/callback",
                                               scope="user-library-read"))
print("test")

#clientID: 01f7063040484f01809353781afb4e5e
#clientSecret: 33348f550604476085efdd549656d82d
#url:  http://127.0.0.1:8888/callback
#link for boxes and user management: https://developer.spotify.com/dashboard/01f7063040484f01809353781afb4e5e

"""taylor_uri = 'spotify:artist:06HL4z0CvFAxyc27GXpf02'
results = sp.artist_albums(taylor_uri, album_type='album')
albums = results['items']
while results['next']:
    results = sp.next(results)
    albums.extend(results['items'])

for album in albums:
    print(album['name'])"""

results = sp.current_user_top_artists(limit=1)

print("Top artist:", results["items"][0]["name"])