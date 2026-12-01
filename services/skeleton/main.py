from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok", "service": "skeleton"}


# ---- Week 4: who's asking? ----
import jwt  # noqa: E402
from fastapi import Header, HTTPException  # noqa: E402

ISSUER = "http://localhost:8080/realms/shop"
keycloak_keys = jwt.PyJWKClient(ISSUER + "/protocol/openid-connect/certs")


@app.get("/me")
def me(authorization: str = Header(default="")):
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="sign in first: no token")
    token = authorization.removeprefix("Bearer ")
    try:
        key = keycloak_keys.get_signing_key_from_jwt(token)
        claims = jwt.decode(token, key.key, algorithms=["RS256"], issuer=ISSUER,
                            options={"verify_aud": False})
    except jwt.PyJWTError as e:
        raise HTTPException(status_code=401, detail=f"invalid token: {e}")
    return {"username": claims["preferred_username"], "roles": claims["realm_access"]["roles"]}
