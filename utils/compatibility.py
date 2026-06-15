def calculate_match(
    user1,
    user2
):

    shared_artists = list(
        set(
            user1["artist_names"]
        )
        &
        set(
            user2["artist_names"]
        )
    )

    shared_tracks = list(
        set(
            user1["track_names"]
        )
        &
        set(
            user2["track_names"]
        )
    )

    shared_genres = list(
        set(
            user1["genres"]
        )
        &
        set(
            user2["genres"]
        )
    )

    artist_score = (
        len(shared_artists) / 10
    ) * 50

    genre_score = (
        len(shared_genres) / 5
    ) * 30

    track_score = (
        len(shared_tracks) / 10
    ) * 20

    score = round(
        artist_score +
        genre_score +
        track_score
    )

    if score >= 80:
        twin_type = (
            "Late Night Story Duo 🌙"
        )

    elif score >= 60:
        twin_type = (
            "Playlist Soulmates 🎶"
        )

    elif score >= 40:
        twin_type = (
            "Casual Music Twins 🎧"
        )

    else:
        twin_type = (
            "Different Universes 💀"
        )

    return {
        "score":
        score,

        "shared_artists":
        shared_artists,

        "shared_tracks":
        shared_tracks,

        "shared_genres":
        shared_genres,

        "twin_type":
        twin_type
    }