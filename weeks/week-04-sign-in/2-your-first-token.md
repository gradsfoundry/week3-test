# Part 2: Your first token

[Week 4](README.md) › Part 2 of 5

**In this part:** Get a token from Keycloak, see what's inside it, and make the skeleton check it: the small version of what orders will do.

---

## 4. Get a token

In real apps, people sign in through the browser (you'll do that in Part 4). To test from the terminal, the `tools/sign-in.py` helper asks Keycloak for a token directly, with a test user's password. From the top of your repo:
```
python tools/sign-in.py asha
```

**You'll see something like:**
```text
Signed in as asha. Inside the token:
  iss (who issued it):     http://localhost:8080/realms/shop
  preferred_username:      asha
  roles:                   customer
  exp (expires):           23:35:19  (in 300 seconds)
Saved in token-asha.txt. Use it with:  curl -H @token-asha.txt ...
```
Those lines are **claims**: facts the token states about Asha.
- `iss` (*issuer*): who made the token. Services only trust tokens from issuers they know.
- `preferred_username` and `roles`: who she is, and what kind of user (all our users are `customer`s).
- `exp` (*expires*): five minutes from now. After that, the token is worthless.

### Look at the token itself

Open `token-asha.txt`. It's one long line: `Authorization: Bearer eyJhbGciOi...`. That's an HTTP **header**, ready for curl. The token is the part after `Bearer `: three parts, separated by dots:
```text
eyJhbGciOiJSUzI1NiIs...   .   eyJleHAiOjE3OTYwNDE5...   .   kD8sP0qL2mZ...
       header                        payload                    signature
```
- The **header** and **payload** are just JSON, encoded so they fit in a header. Anyone can read them: that's what `sign-in.py` just did. **Never put a secret inside a token.**
- The **signature** is what makes it trustworthy. Keycloak signs the token with its **private key**, which never leaves Keycloak. Anyone can check the signature with Keycloak's **public key**, which Keycloak publishes. Change a single character, and the check fails.

That token is a key to Asha's account, for five minutes. Keep it out of Git. Open `.gitignore`, add this line at the end, and save:
```text
token-*.txt
```

---

## 5. Make the skeleton check a token

📖 **Official docs:** [PyJWT](https://pyjwt.readthedocs.io/en/stable/), and [FastAPI: headers](https://fastapi.tiangolo.com/tutorial/header-params/).

Before changing the real orders service, try it on your skeleton. Add the package that reads and checks JWTs:
```
cd services/skeleton
uv add pyjwt cryptography
```
Add this to the end of `services/skeleton/main.py`:
```python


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
```
- `authorization: str = Header(...)`: read the request's `Authorization` header.
- `PyJWKClient(...)`: fetches Keycloak's **public keys** from that address (Keycloak publishes them there).
- `jwt.decode(...)`: checks the **signature** with the public key, that the token hasn't **expired**, and that the **issuer** is our Keycloak. Only if all of that passes do you get the claims. Otherwise it raises an error, and the service answers **401**.
- `# noqa: E402` tells code checkers that the imports here, halfway down the file, are on purpose.

Run the skeleton:
```
uv run uvicorn main:app --port 8000 --reload
```
In your second terminal, at the top of your repo, try it three ways:

| Try | Command | You'll see |
|---|---|---|
| no token | `curl http://localhost:8000/me` | `{"detail":"sign in first: no token"}` |
| Asha's token | `curl -H @token-asha.txt http://localhost:8000/me` | `{"username":"asha","roles":["customer"]}` |
| Ravi's token | `python tools/sign-in.py ravi`, then `curl -H @token-ravi.txt http://localhost:8000/me` | `{"username":"ravi","roles":["customer"]}` |

(If Asha's token has expired since, run `python tools/sign-in.py asha` again. Tokens only last five minutes.)

**Now try to cheat.** Open `token-asha.txt`, change one letter somewhere in the **last** part (the signature), save, and call `/me` with it again.

**You'll see:**
```text
{"detail":"invalid token: Signature verification failed"}
```
One letter, and the token is worthless. That's what stops anyone forging a token that says they're someone else. Get a fresh one: `python tools/sign-in.py asha`.

Stop the skeleton (**Ctrl+C**), and run its test, to check nothing broke:
```
uv run pytest
cd ../..
```

Commit what you have so far (you're still on the `customers-sign-in` branch):
```
git add keycloak tools compose.yaml .gitignore services/skeleton
git commit -m "Add Keycloak, and check tokens in the skeleton"
```
Check that no `token-*.txt` file is in that commit: `git status` should list none of them.

---

✅ **Part 2 done.** Next: **[Part 3: Orders checks who's asking](3-orders-checks-who-is-asking.md)** →
