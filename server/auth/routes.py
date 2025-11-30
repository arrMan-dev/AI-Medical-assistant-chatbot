from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from server.auth.models import SignupRequest
from server.auth.hash_utils import hash_password, verify_password
from server.config.database_access import users_collection

router = APIRouter()
security = HTTPBasic()


def authenticate(credentials: HTTPBasicCredentials = Depends(security)):
    user = users_collection.find_one({"username": credentials.username})
    if not user or not verify_password(credentials.password, user['password']):
        raise HTTPException(status_code=401, details="Invalid credentials")
    return {"username": user["username"], "role": user["role"]}


@router.post("/signup")
async def signup(req: SignupRequest):
    if users_collection.find_one({"username": req.username}):
        raise HTTPException(status_code=400, details="User already exists")
    users_collection.insert_one({
        "username": req.username,
        "password": hash_password(req.password),
        "role": req.role
    })
    return {"message": "User created successfully"}


@router.get("/login")
def login(user=Depends(authenticate)):
    return {"message": f"Welcome {user['username']}", "role": user["role"]}
