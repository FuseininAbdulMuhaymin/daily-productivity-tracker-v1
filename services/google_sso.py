from urllib.parse import urlencode
from fastapi import Depends
import httpx
from fastapi import  status

from config import settings
from security import auth


GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USERINFO_URL = "https://openidconnect.googleapis.com/v1/userinfo"


def build_login_url(state:str)-> str:
    """Build the URL to send the user to Google"""
    params = {
        "client_id": settings.google_client_id,
        "redirect_uri": settings.google_redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "state": state,
        "access_type": "online",
        "prompt": "select_account",
    }
    return f"{GOOGLE_AUTH_URL}?{urlencode(params)}"

async def exchange_code_for_token(code: str) -> dict:
    """Step 2: Exchange the code Google gave us for user info"""
    data = {
        "code":code,
        "client_id":settings.google_client_id,
        "client_secret":settings.google_client_secret,
        "redirect_uri":settings.google_redirect_uri,
        "grant_type":"authorization_code",
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(GOOGLE_TOKEN_URL,data=data)
    response.raise_for_status()
    return response.json() 

async def get_user_info(access_token:str) -> dict:
    """Job 3:ask Google who this user is"""
    
    headers = {"Authorization": f"Bearer {access_token}"}
    async with httpx.AsyncClient() as client:
        response = await client.get(GOOGLE_USERINFO_URL,headers=headers)
    response.raise_for_status()
    return response.json()
    
