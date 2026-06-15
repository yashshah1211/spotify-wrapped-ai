from collections import Counter
import requests


GENRE_MAP = {
    "Seedhe Maut": "Desi Hip Hop",
    "KR$NA": "Desi Hip Hop",
    "Raftaar": "Desi Hip Hop",
    "Divine": "Desi Hip Hop",
    "Emiway Bantai": "Desi Hip Hop",

    "Kishore Kumar": "Retro Bollywood",
    "Mohammed Rafi": "Retro Bollywood",
    "Lata Mangeshkar": "Retro Bollywood",
    "Asha Bhosle": "Retro Bollywood",

    "Arijit Singh": "Bollywood",
    "Atif Aslam": "Bollywood",
    "Shreya Ghoshal": "Bollywood"
}


def fetch_user_data(
    access_token,
    time_range="medium_term"
):

    headers = {
        "Authorization":
        f"Bearer {access_token}"
    }

    # USER PROFILE
    user_profile = requests.get(
        "https://api.spotify.com/v1/me",
        headers=headers
    ).json()

    # TOP ARTISTS
    top_artists_data = requests.get(
        f"https://api.spotify.com/v1/me/top/artists"
        f"?limit=10&time_range={time_range}",
        headers=headers
    ).json()

    top_artists = []
    artist_names = []
    genres = []

    for artist in top_artists_data.get(
        "items", []
    ):

        artist_name = artist.get(
            "name",
            "Unknown Artist"
        )

        artist_names.append(
            artist_name
        )

        genre = GENRE_MAP.get(
            artist_name,
            "Mixed"
        )

        genres.append(
            genre
        )

        image_url = ""

        if artist.get("images"):
            image_url = artist[
                "images"
            ][0].get("url", "")

        top_artists.append({
            "name":
            artist_name,

            "image":
            image_url
        })

    # TOP TRACKS
    top_tracks_data = requests.get(
        f"https://api.spotify.com/v1/me/top/tracks"
        f"?limit=10&time_range={time_range}",
        headers=headers
    ).json()

    top_tracks = []
    track_names = []

    for track in top_tracks_data.get(
        "items", []
    ):

        track_name = track.get(
            "name",
            "Unknown Track"
        )

        track_names.append(
            track_name
        )

        image_url = ""

        album = track.get(
            "album", {}
        )

        images = album.get(
            "images", []
        )

        if images:
            image_url = images[
                0
            ].get("url", "")

        top_tracks.append({
            "name":
            track_name,

            "image":
            image_url
        })

    genre_count = Counter(
        genres
    )

    top_genre = (
        genre_count
        .most_common(1)[0][0]
        if genre_count
        else "Unknown"
    )

    return {
        "name":
        user_profile.get(
            "display_name",
            "Spotify User"
        ),

        "top_artists":
        top_artists,

        "top_tracks":
        top_tracks,

        "artist_names":
        artist_names,

        "track_names":
        track_names,

        "genres":
        genres,

        "top_genre":
        top_genre,

        "favorite_artist":
        top_artists[0]["name"]
        if top_artists
        else "Unknown",

        "diversity_score":
        len(set(genres))
    }