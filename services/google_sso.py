import token

import httpx
import os

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
GOOGLE_REDIRECT_URI = os.getenv("GOOGLE_REDIRECT_URI")


GOOGLE_AUTH_URL = "http://account.google.com/o/oauth2/v2/auth"
GOOGLE_TOKEN_URL = "https://oauth2.googleapis.com/token"
GOOGLE_USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo" 


def get_google_login_url() -> str:
    """step 1:Build the URL to send the user to Google """
    
    params = {
        "client_id": GOOGLE_CLIENT_ID,
        "redirect_uri" :GOOGLE_REDIRECT_URI,
        "scope" : "openid email profile"
    }
    query = "&".join(f"k{k}={v} for k ,v in params.items()")
    return f"{GOOGLE_AUTH_URL}?{query}"

async def get_google_user_info(code:str) -> dict:
  """step 2: Exchange the code Google gave y0u for the  info"""
  async with httpx.AsyncClent() as Client:
      token_respoonse = await client.post(GOOGLE_TOKEN_URL,data={
          "code":code,
          "client_id": GOOGLE_CLIENT_ID,
          "client_secret":GOOGLE_CLIENT_SECRET,
          "redirect_uri":GOOGLE_REDIRECT_URI,
          "grant_type":"authorization_code"
      })
      
token_data = token_reponse.json
google_access_token = token_data.get("")