import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(client_id="01f7063040484f01809353781afb4e5e",
                                               client_secret="33348f550604476085efdd549656d82d",
                                               redirect_uri="http://127.0.0.1:8888/callback",
                                               scope="user-top-read user-read-recently-played"))

results = sp.current_user_recently_played(limit=10)

print(results)

print("\n--- Melodii recent ascultate ---")
for item in results["items"]:
    track = item["track"]
    artist = track["artists"][0]["name"]
    song = track["name"]
    played_at = item["played_at"]
    print(f"{artist} - {song} (ascultat la {played_at})")
