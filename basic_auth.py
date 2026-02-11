from fastapi import FastAPI,status,Depends,HTTPException
from fastapi.security import HTTPBasic,HTTPBasicCredentials

app = FastAPI()
security = HTTPBasic()

USERNAME = "user"
PASSWORD = "secret"

@app.get("/basic-protected")
def basic_protected(
    credentials:HTTPBasicCredentials = Depends(security)):
   
   if(
      credentials.username != USERNAME
      or credentials.password != PASSWORD
   ):
      raise HTTPException(
         status_code= status.HTTP_401_UNAUTHORIZED,
         detail="Invalid credentials",
         headers={"WW-Authenticate":"Basic"}
      )
   
   return{
      "message":"You are authenticate"
   }