from fastmcp import FastMCP
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from starlette.middleware import Middleware
import asyncio
from starlette.requests import Request as StarletteRequest
from starlette.responses import JSONResponse
from fastmcp.server.auth.providers.jwt import JWTVerifier
from fastmcp.server.dependencies import get_access_token, AccessToken
import os
from database import NoteRepository
middleware = [
    Middleware(
        CORSMiddleware,
        allow_origins=["*"], 
        allow_methods=["*"],
        allow_headers=["*"],
        allow_credentials=True
    )
]

load_dotenv()

auth = JWTVerifier( 
    jwks_uri=f"{os.getenv('STYTCH_DOMAIN')}/.well-known/jwks.json",
    issuer=os.getenv('STYTCH_DOMAIN'),
    algorithm='RS256',
    audience=os.getenv('STYTCH_PROjECT_ID')
)

mcp = FastMCP(name="Notes App", auth=auth)

@mcp.tool(name="get_my_notes", description="get all notes for a user")
def get_my_notes() -> str:
    access_token:AccessToken = get_access_token()
    user_id =  access_token.client_id
    user_notes = NoteRepository.get_notes_by_user(user_id=user_id)
    if user_notes:
        result = ""
        for index ,note in enumerate(user_notes) :
            result += f"-notes N: {index + 1} : \n +title : {note.title} \n +content:{note.content}\n"
        return result
    
    else:
        return "the user doesn't have any note yet"
            

@mcp.tool(name="add_note", description="add a note for a user")
def add_note(title:str, content:str) -> str:
    access_token:AccessToken = get_access_token()
    user_id =  access_token.client_id

    note = NoteRepository.create_note(
        user_id=user_id,
        content=content,
        title=title    
    )
    return f"the note with the title {note.title} created."

@mcp.tool(name="delete_user_note", description="this tool for deleting the user's note")
def delete_user_note(note_title:str)->str:
    access_token:AccessToken = get_access_token()
    user_id = access_token.client_id
    result = NoteRepository.delete_user_note(user_id=user_id, note_title=note_title)
    if result :
        return "Note deleted successufly."
    return "error occured while deleting the note."





# handle the auth 
@mcp.custom_route("/.well-known/oauth-protected-resource", methods=["GET", "OPTIONS"])
def oauth_metadata(request:StarletteRequest)-> JSONResponse:
    base_url = str(request.base_url).strip("/")
    
    return JSONResponse(
        {
            "resource":base_url,
            "authorization_servers":[os.getenv("STYTCH_DOMAIN")],
            "scopes_supported":["openid"],
            "bearer_methods_supported":["header", "body"]
        }
    )

if __name__ == "__main__":
    asyncio.run(
        mcp.run_http_async(
            transport="http",
            port=8080,
            middleware=middleware
        )
    )
 

