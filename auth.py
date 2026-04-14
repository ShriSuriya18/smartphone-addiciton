from fastapi import HTTPException

def simple_login(username: str, password: str):
    if username == "admin" and password == "1234":
        return True
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")