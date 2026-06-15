import random


def generate_roast(
    artists,
    genres,
    diversity_score
):

    artists_lower = [
        a.lower()
        for a in artists
    ]

    genres_lower = [
        g.lower()
        for g in genres
    ]

    # 1. Emotional Damage Mode
    if (
        "retro bollywood"
        in genres_lower
    ):

        roasts = [

            "Your playlist screams "
            "'I'm fine' while actively "
            "healing from emotional damage 😭",

            "You listen to old songs "
            "like heartbreak is a hobby 💔",

            "Spotify thinks you're "
            "either in love or recovering."
        ]

        return random.choice(
            roasts
        )

    # 2. Lyrical Menace Mode
    dhh_artists = [
        "seedhe maut",
        "kr$na",
        "raftaar",
        "divine",
        "emiway bantai"
    ]

    if any(
        artist in artists_lower
        for artist in dhh_artists
    ):

        roasts = [

            "Bro listens like he's "
            "preparing for a rap battle "
            "nobody asked for 🎤",

            "Your playlist sounds like "
            "bars, ego and hidden trauma 😭",

            "You definitely think "
            "you can win rap arguments."
        ]

        return random.choice(
            roasts
        )

    # 3. Commitment Issues
    if diversity_score >= 5:

        roasts = [

            "Your music taste has "
            "commitment issues. "
            "Pick a genre 😭",

            "Spotify gave up trying "
            "to understand you.",

            "You change genres "
            "faster than moods 💀"
        ]

        return random.choice(
            roasts
        )

    # 4. NPC Listener
    if diversity_score <= 1:

        roasts = [

            "You found one artist "
            "and said: yes, "
            "this is my personality.",

            "Spotify desperately wants "
            "you to discover someone new 😭",

            "Your playlist has "
            "zero plot twists."
        ]

        return random.choice(
            roasts
        )

    # 5. Main Character Mode
    cinematic = [
        "indie",
        "cinematic",
        "alternative"
    ]

    if any(
        g in genres_lower
        for g in cinematic
    ):

        roasts = [

            "You don't walk home. "
            "You stare dramatically "
            "out windows like life "
            "is a movie 🌙",

            "Your playlist screams "
            "'main character energy'.",

            "You're one rainy night "
            "away from a movie montage."
        ]

        return random.choice(
            roasts
        )

    # 6. Gym Villain Arc
    gym_artists = [
        "travis scott",
        "kendrick lamar",
        "drake"
    ]

    if any(
        artist in artists_lower
        for artist in gym_artists
    ):

        roasts = [

            "Your playlist sounds like "
            "you're one inconvenience "
            "away from becoming "
            "a supervillain 💀",

            "Gym arc detected.",

            "You definitely stare "
            "at yourself in mirrors "
            "between sets 😭"
        ]

        return random.choice(
            roasts
        )

    # 7. Time Traveler
    if (
        "retro bollywood"
        in genres_lower
        and
        "desi hip hop"
        in genres_lower
    ):

        roasts = [

            "Spotify is confused. "
            "Are you 22 or secretly "
            "someone's grandfather? 🕰️",

            "Seedhe Maut and Kishore Kumar "
            "in the same playlist is "
            "emotional cardio 😭",

            "You switch between "
            "lyrical warfare and heartbreak."
        ]

        return random.choice(
            roasts
        )

    # Default
    return (
        "Your playlist is somehow "
        "more confusing than your "
        "life choices 😭"
    )