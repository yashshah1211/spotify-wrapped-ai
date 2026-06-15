import google.generativeai as genai
import os

GEMINI_API_KEY = os.getenv(
    "GEMINI_API_KEY"
)

genai.configure(
    api_key=GEMINI_API_KEY
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)


def generate_personality(
    artists,
    songs,
    genres
):

    prompt = f"""
You are a Spotify Wrapped
music personality generator.

Artists:
{artists}

Songs:
{songs}

Genres:
{genres}

Generate:

TITLE:
DESCRIPTION:
"""

    try:

        response = (
            model.generate_content(
                prompt
            )
        )

        text = response.text

        title = (
            "The Music Explorer"
        )

        description = (
            "Your music taste evolves."
        )

        for line in text.split(
            "\n"
        ):

            if line.startswith(
                "TITLE:"
            ):
                title = (
                    line.replace(
                        "TITLE:",
                        ""
                    ).strip()
                )

            elif line.startswith(
                "DESCRIPTION:"
            ):
                description = (
                    line.replace(
                        "DESCRIPTION:",
                        ""
                    ).strip()
                )

        return {
            "title":
            title,

            "description":
            description
        }

    except Exception:

        genres = set(genres)

        if (
            "Desi Hip Hop"
            in genres
            and
            "Retro Bollywood"
            in genres
        ):
            return {
                "title":
                "The Midnight Storyteller",

                "description":
                "You balance lyrical rap "
                "with timeless classics."
            }

        return {
            "title":
            "The Music Explorer",

            "description":
            "Your taste constantly evolves."
        }