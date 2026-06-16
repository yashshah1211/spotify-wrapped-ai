from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
from starlette.middleware.sessions import SessionMiddleware

from utils.spotify import fetch_user_data
from utils.personality import generate_personality
from utils.compatibility import calculate_match
from utils.roast import generate_roast

import requests
import uuid
import os

load_dotenv()

app = FastAPI()
app.add_middleware(
    SessionMiddleware,
    secret_key="spotify_wrapped_secret"
)

templates = Jinja2Templates(
    directory="templates"
)

CLIENT_ID = os.getenv(
    "CLIENT_ID"
)

CLIENT_SECRET = os.getenv(
    "CLIENT_SECRET"
)

REDIRECT_URI = os.getenv(
    "REDIRECT_URI"
)


ROOMS = {}


@app.get("/")
def home():
    return RedirectResponse(
        "/login"
    )


@app.get("/login")
def login():

    scope = "user-top-read"

    auth_url = (
        "https://accounts.spotify.com/authorize"
        f"?client_id={CLIENT_ID}"
        "&response_type=code"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope={scope}"
    )

    return RedirectResponse(
        auth_url
    )


@app.get("/callback")
def callback(
    code: str,
    request: Request
    ):

    

    token_url = (
        "https://accounts.spotify.com/api/token"
    )

    response = requests.post(
        token_url,
        data={
            "grant_type":
            "authorization_code",

            "code":
            code,

            "redirect_uri":
            REDIRECT_URI,

            "client_id":
            CLIENT_ID,

            "client_secret":
            CLIENT_SECRET
        }
    )

    token_data = response.json()

    request.session[
    "access_token"
] = token_data.get(
    "access_token"
)

    return RedirectResponse(
        "/dashboard"
    )


@app.get("/dashboard")
def dashboard(
    request: Request,
    time_range: str = "medium_term"
):

    

    access_token = request.session.get(
    "access_token"
)

    if not access_token:
        return RedirectResponse(
            "/login"
        )

    user = fetch_user_data(
    access_token,
        time_range
    )

    personality = (
        generate_personality(
            user["artist_names"],
            user["track_names"],
            user["genres"]
        )
    )
    roast = generate_roast(
       user["artist_names"],
       user["genres"],
       user["diversity_score"]
)


    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={

        "name":
        user["name"],

        "top_artists":
        user["top_artists"],

        "top_tracks":
        user["top_tracks"],

        "top_genre":
        user["top_genre"],

        "favorite_artist":
        user["favorite_artist"],

        "diversity_score":
        user[
            "diversity_score"
        ],

        "avg_popularity":
        75,

        "personality_title":
        personality["title"],

        "personality_description":
        personality[
            "description"
        ],

        "time_range":
        time_range,

        "roast":
        roast
    }
)



# ==========================
# CREATE ROOM
# ==========================

@app.get("/create-room")
def create_room(
    request: Request
):

    
    global ROOMS
    access_token = request.session.get(
    "access_token"
)

    if not access_token:
     return RedirectResponse(
        "/login"
    )

    room_id = str(
        uuid.uuid4()
    )[:8]

    user_data = fetch_user_data(
        access_token,
        "long_term"
    )

    ROOMS[room_id] = {
        "user1":
        user_data
    }

    return RedirectResponse(
        f"/compare/{room_id}"
    )


# ==========================
# COMPARE PAGE
# ==========================

@app.get("/compare/{room_id}")
def compare_room(
    request: Request,
    room_id: str
):

    if room_id not in ROOMS:

        return {
            "error":
            "Invalid room"
        }

    room = ROOMS[room_id]

    # Friend not joined yet
    if "user2" not in room:

        return templates.TemplateResponse(
            request=request,
            name="compare_waiting.html",
            context={
                "room_id":
                room_id
            }
        )

    result = calculate_match(
        room["user1"],
        room["user2"]
    )

    return templates.TemplateResponse(
        request=request,
        name="compatibility.html",
        context={

            "score":
            result["score"],

            "shared_artists":
            result[
                "shared_artists"
            ],

            "shared_tracks":
            result[
                "shared_tracks"
            ],

            "shared_genres":
            result[
                "shared_genres"
            ],

            "twin_type":
            result[
                "twin_type"
            ],

            "user1":
            room["user1"][
                "name"
            ],

            "user2":
            room["user2"][
                "name"
            ]
        }
    )


# ==========================
# FRIEND LOGIN
# ==========================


@app.get("/join/{room_id}")
def join_room(
    room_id: str,
    request: Request
):

    if room_id not in ROOMS:

        return {
            "error":
            "Invalid room"
        }

    scope = "user-top-read"

    base_url = str(
        request.base_url
    ).rstrip("/")

    callback_url = (
        f"{base_url}/callback-friend"
    )

    print(callback_url)

    auth_url = (
        "https://accounts.spotify.com/authorize"
        f"?client_id={CLIENT_ID}"
        "&response_type=code"
        f"&redirect_uri={callback_url}"
        f"&scope={scope}"
        f"&state={room_id}"
    )

    return RedirectResponse(
        auth_url
    )


@app.get("/callback-friend")
def callback_friend(
    code: str,
    state: str,
    request: Request
):

    global ROOMS

    base_url = str(
        request.base_url
    ).rstrip("/")

    callback_url = (
        f"{base_url}/callback-friend"
    )

    token_url = (
        "https://accounts.spotify.com/api/token"
    )

    response = requests.post(
        token_url,
        data={

            "grant_type":
            "authorization_code",

            "code":
            code,

            "redirect_uri":
            callback_url,

            "client_id":
            CLIENT_ID,

            "client_secret":
            CLIENT_SECRET
        }
    )



    token_data = response.json()

    access_token = token_data.get(
        "access_token"
    )

    friend_data = fetch_user_data(
        access_token,
        "long_term"
    )

    ROOMS[state][
        "user2"
    ] = friend_data

    return RedirectResponse(
        f"/compare/{state}"
    )