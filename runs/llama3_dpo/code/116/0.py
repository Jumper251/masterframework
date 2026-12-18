from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel

# Define the model for the user data
class User(BaseModel):
    username: str
    password: str

# Define the FastAPI app
app = FastAPI()

# Mocked function to simulate authentication
def get_auth():
    # Replace this with your actual authentication logic
    auth_users = {
        "admin": {"password": "password", "is_mod": True}
    }
    def auth(username: str, password: str, session: str):
        user = auth_users.get(username)
        if user and user["password"] == password:
            return user["is_mod"]
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return auth

# Define the check_mod function
async def check_mod(username: str, password: str, session: str, auth=Depends(get_auth)):
    """Check if a user is a moderator."""
    return await auth(username, password, session)
