from urllib.parse import urlencode
from sqlachemy import Depends
import httpx
from fastapi import  status

from config import settings
from security import auth


GOOGLE_AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapi.com/token"
GOOGLE_USERINFO_URL = "https://openconnect.googleapi.com/v1/userinfo" 


def build_loin_url(state:str)-> str:
    """build google login page address"""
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

async def exchange_code_for_token(code:str) -> dict:
    """Job 2:trade the tempoerary 'code' for an access token."""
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
    
    headers = {"Authorization:"f"Barrer{access_token}"}
    async with httpx.AsyncClient() as client:
        response = await client.get(GOOGLE_USERINFO_URL,headers=headers)
    response.raise_for_status()
    return response.json()
    