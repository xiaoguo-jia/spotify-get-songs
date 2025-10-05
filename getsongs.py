import json
from dotenv import load_dotenv
import os
import base64
from requests import post, get
load_dotenv()

client_id = os.getenv("CLIENT_ID")
client_secret = os.getenv("CLIENT_SECRET")


def get_token():
    auth_string = client_id + ":" + client_secret
    auth_bytes = auth_string.encode("utf-8")
    auth_base64  = str(base64.b64encode(auth_bytes), "utf-8")


    url = "https://accounts.spotify.com/api/token"
    headers = {
        "Authorization": "Basic " + auth_base64,
        "Content-Type": "application/x-www-form-urlencoded"
    }

    data = {"grant_type": "client_credentials"}
    result = post(url, headers=headers, data=data)
    json_result = json.loads(result.content)
    print(list(json_result.keys()))
    token = json_result["access_token"]
    return token

def get_auth_header(token):
    return {"Authorization": "Bearer " + token}


def get_artist_id_by_name(token, artist_name):
    url = "https://api.spotify.com/v1/search"
    headers = get_auth_header(token)
    query = f"?q={artist_name}&type=artist&limit=1"

    query_url = url + query
    result = get(query_url, headers=headers)
    json_result = json.loads(result.content)

    id = json_result['artists']['items'][0]["id"]
    first_artist = json_result['artists']['items'][0]["name"]
    print(f"artist that id was gotten for: {json.dumps(first_artist, indent=4)}")

    return id

def get_album_id_by_name(token, album_name):
    url = "https://api.spotify.com/v1/search"
    headers = get_auth_header(token)
    query = f"?q={album_name}&type=album&limit=1"

    query_url = url + query
    result = get(query_url, headers=headers)
    json_result = json.loads(result.content)

    print(json.dumps(json_result, indent=4))
    id = json_result['albums']['items'][0]["id"]
    first_album = json_result['albums']['items'][0]["name"]
    print(f"album that id was gotten for: {json.dumps(first_album, indent=4)}")

    return id


def get_all_albums_from_artist(token, artist_id):
    url = f"https://api.spotify.com/v1/artists/{artist_id}/albums"
    headers = get_auth_header(token)
    
    params = {
    "limit": 50
    }

    result = get(url, headers=headers, params=params)
    json_result = json.loads(result.content)

    # print(json.dumps(json_result, indent=4))
    all_albums = json_result["items"]
    num_albums = len(all_albums)
    album_names = [album["name"] for album in all_albums]
    album_ids = [album["id"] for album in all_albums]
    for i in range(10):
        print(album_names[i])
    print(num_albums)
    return album_ids


def get_all_album_tracks(token, album_id):
    url = f"https://api.spotify.com/v1/albums/{album_id}/tracks"
    headers = get_auth_header(token)

    result = get(url, headers=headers)
    json_result = json.loads(result.content)
    # print(json.dumps(json_result, indent=4))

    all_tracks = json_result["items"]
    track_names = [track["name"] for track in all_tracks]
    track_ids = [track["id"] for track in all_tracks]
    
    print(track_names)
    return track_ids

def get_track_bpm(token, track_id):
    url = f"https://api.spotify.com/v1/audio-features/{track_id}"
    headers = get_auth_header(token)

    result = get(url, headers=headers)
    json_result = json.loads(result.content)
    print(json.dumps(json_result, indent=4))




def get_tracks_from_artist_id(token, artist_id):
    pass

def get_tracks_from_album_id(token, album_id):
    pass



token =  get_token()
# print(token)
# id = get_artist_id_by_name(token=token, artist_name="Taylor")
# print(f"artist id: {id}")
# get_all_albums_from_artist(token=token, artist_id=id)

album_id = get_album_id_by_name(token, "GABRIELA")
track_ids = get_all_album_tracks(token=token, album_id=album_id)

for id in track_ids:
    get_track_bpm(token, id)
