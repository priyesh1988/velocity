
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import jwt
import datetime

SECRET = "supersecret"

app = FastAPI()

class Login(BaseModel):
    tenant_id: str

class Deploy(BaseModel):
    tenant_id: str
    app: str
    environment: str
    risk_level: str

@app.post("/login")
def login(data: Login):
    payload = {
        "tenant": data.tenant_id,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }
    token = jwt.encode(payload, SECRET, algorithm="HS256")
    return {"token": token}

@app.post("/deploy")
def deploy(req: Deploy, authorization: str = Header(None)):
    if not authorization:
        raise HTTPException(status_code=401, detail="Missing token")
    token = authorization.split(" ")[1]
    jwt.decode(token, SECRET, algorithms=["HS256"])

    decision = {
        "namespace": f"{req.tenant_id}-{req.environment}",
        "replicas": 3 if req.risk_level == "high" else 1,
        "hpa_enabled": req.risk_level == "high"
    }
    return {"decision": decision, "status": "initiated"}

@app.get("/health")
def health():
    return {"status":"ok"}
