# Part 1: Sign-in, and Keycloak

[Week 4](README.md) › Part 1 of 5

**In this part:** Learn the few ideas behind signing in, then start Keycloak and look around inside it.

---

## 1. The ideas

📖 **Official docs:** [OAuth 2.0](https://oauth.net/2/), [How OpenID Connect works](https://openid.net/developers/how-connect-works/), and [Introduction to JWT](https://www.jwt.io/introduction).

Signing in sounds simple, but every company gets it wrong at least once, so they all use the same few standards. Three ideas:

| | What it is | Simply |
|---|---|---|
| **OAuth 2.0** | *"OAuth 2.0 is the industry-standard protocol for authorization."* ([oauth.net](https://oauth.net/2/)) | the rules for how an app gets a **token** that lets it act for a user, without ever seeing their password |
| **OpenID Connect** | *"OpenID Connect is an interoperable authentication protocol based on the OAuth 2.0 framework of specifications (IETF RFC 6749 and 6750)."* ([openid.net](https://openid.net/developers/how-connect-works/)) | OAuth 2.0, plus a standard way to say **who** the user is. "Sign in with Google" is OpenID Connect |
| **JWT** | *"JSON Web Token (JWT) is an open standard (RFC 7519) that defines a compact and self-contained way for securely transmitting information between parties as a JSON object."* ([jwt.io](https://www.jwt.io/introduction)) | the **token** itself: who you are, your roles, and when it expires, **signed**, so nobody can change it |

Two words people mix up:
- **Authentication**: proving **who** you are (signing in).
- **Authorization**: deciding what you're **allowed** to do (a customer can't see other customers' orders).

How it fits together, this week:
```mermaid
flowchart LR
  U["Asha (customer)"] -->|"1. signs in"| K["Keycloak"]
  K -->|"2. gives her a token (a JWT)"| U
  U -->|"3. sends the token with each request"| O["orders"]
  O -->|"4. checks the signature, using Keycloak's public key"| K
```
The important part is step 4. Orders never sees Asha's password. It only checks that the token was really **signed by Keycloak**, and hasn't **expired**. Then it knows it's Asha.

---

## 2. Keycloak

📖 **Official docs:** [Keycloak](https://www.keycloak.org/), and [Getting started with Docker](https://www.keycloak.org/getting-started/getting-started-docker).

**What it is:** *"Open Source Identity and Access Management"* ([keycloak.org](https://www.keycloak.org/))

**Simply:** a ready-made sign-in service. It keeps the users and their passwords, shows the login page, and hands out signed tokens. Our services never handle passwords at all: they just check Keycloak's tokens. Teams use Keycloak, or a hosted service that works the same way (like Auth0, Okta, or AWS Cognito).

### Bring in this week's files

Start a branch:
```
git checkout -b customers-sign-in
```
This week's files are in `weeks/week-04-sign-in/code`. In VS Code's file panel, copy these two folders to the **top** of your repo (right-click → **Copy**, then right-click the top of the file panel → **Paste**):
- `keycloak/`: the settings for our sign-in **realm**, called `shop`;
- `tools/`: a small helper you'll use in Part 2.

Open `keycloak/shop-realm.json`, and look around. A **realm** is one separate set of users and settings. Ours has:
- one **role**: `customer`;
- one **client**, `shop-app`: an app that's allowed to sign people in (the shop's website and mobile app);
- two test **users**, both customers: `asha` and `ravi`.

(Real passwords never go in Git. These are made-up test users, for your laptop only.)

### Add Keycloak to Compose

Open `compose.yaml`. Near the bottom there's a line `volumes:`, with no spaces in front of it. Add this **just above** that line, so it's the last service (indented by two spaces, like `db:`), with an empty line before `volumes:`:
```yaml
  keycloak:
    image: quay.io/keycloak/keycloak:26.8
    command: start-dev --import-realm
    ports:
      - "8080:8080"
    environment:
      KC_BOOTSTRAP_ADMIN_USERNAME: admin
      KC_BOOTSTRAP_ADMIN_PASSWORD: ${KEYCLOAK_ADMIN_PASSWORD}
      KC_HOSTNAME: http://localhost:8080
      KC_HOSTNAME_BACKCHANNEL_DYNAMIC: "true"
    volumes:
      - ./keycloak:/opt/keycloak/data/import
```
- `start-dev --import-realm`: start in **development** mode (simple, no HTTPS: for laptops only, never for real customers), and load every realm file found in `/opt/keycloak/data/import`.
- `volumes: ./keycloak:...`: that's your `keycloak/` folder, with `shop-realm.json` in it.
- `KC_BOOTSTRAP_ADMIN_...`: the first admin account, to sign in to Keycloak's own admin pages.
- `KC_HOSTNAME`: the address Keycloak calls itself, in every token. You'll see why it matters in Part 3.

Add the admin password to the `.env` at the top of your repo (a made-up one of your own):
```text
KEYCLOAK_ADMIN_PASSWORD=a-made-up-admin-password
```

Start just Keycloak:
```
docker compose up -d keycloak
```
It takes up to a minute to start the first time. Check its log until it's ready:
```
docker compose logs keycloak
```

**You'll see something like, near the end:**
```text
keycloak-1  | ... Realm 'shop' imported
keycloak-1  | Running the server in development mode. DO NOT use this configuration in production.
keycloak-1  | ... Keycloak 26.8.2 on JVM (powered by Quarkus 3.40.1.1) started in 9.174s. Listening on: http://0.0.0.0:8080
```
`Realm 'shop' imported`: your realm file was loaded. The warning is Keycloak being honest: development mode is for laptops, never for real customers. (A few other `WARN` lines about "deprecated features" are normal, and safe to ignore.)

---

## 3. Look around inside Keycloak

Open **http://localhost:8080/admin** in your browser, and sign in as `admin`, with the password from your `.env`.

Keycloak opens on its own **master** realm, which is for managing Keycloak itself. Switch to the **shop** realm (the realm list is at the top left), and look at:

| Where | What you'll find |
|---|---|
| **Users** | `asha` and `ravi`. Click one, then **Role mapping**: both have the `customer` role |
| **Realm roles** | `customer` (Keycloak also adds a few of its own, starting `default-roles` and `offline_access`: ignore those) |
| **Clients** | `shop-app`: the shop's web page and app. This is who is allowed to ask for tokens |
| **Realm settings → Tokens** | **Access Token Lifespan**: 5 minutes. Tokens are short-lived on purpose (Part 5) |

Everything here came from `shop-realm.json`. That's how teams keep their sign-in settings **in Git**, the same everywhere, instead of clicking them in by hand.

Leave Keycloak running.

---

✅ **Part 1 done.** Next: **[Part 2: Your first token](2-your-first-token.md)** →
