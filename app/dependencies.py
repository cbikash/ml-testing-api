from typing import Annotated

from fastapi import Header, HTTPException

async def get_token_header(x_token: Annotated[str | None, Header()] = None):
    if x_token != "fake-super-secret-token":
        raise HTTPException(status_code=400, detail="X-Token header invalid")
    
async def get_query_token(q: Annotated[str | None, Header()] = None):
    if q != "fake-query-token":
        raise HTTPException(status_code=400, detail="Query token invalid")