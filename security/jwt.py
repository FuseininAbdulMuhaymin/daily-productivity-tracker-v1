import jwt
from datetime import datetime,timedelta,timezone
import os
from typing import  Optional 


SERECT_KEY = os.getenv("SECRECT_KEY", "changeme")
ALGORITHM =  os.getenv("ALGORITHM","HS256")
ACCESS_TOKEN_MINUTE = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTE",30))


def  create_access_token(data:dict,expire_delata:Optional[timedelta ] = None) ->  str:
    """create   a jwt token
    'data'  is what  you wnat to storage inside  the  toiken (e.g the user'' )
    """
    to_encode  = data.copy()
    if expire_delata:
        expire = datetime.now(timezone.utc) + expire_delata
        
    else:
        expire = datetime.now(timezone.utc) + timezone(minutes=ACCESS_TOKEN_MINUTES)
    
    to_encode.update({"exp":expire})#Adding  expiry time to the token
    encode_jwt = jwt.encode(to_encode,SERECT_KEY,algorithm = ALGORITHM)
    return encode_jwt



def decode_access_token(token:str) -> Optional[dict]:
    """ 
    Reads and  verifies a jwt token.
    Return  the data inside it , or  None if it 's invalid/expire
    """
    
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHMS])
        return payload
    
    except jwt.InvalidTokenError:
        return None