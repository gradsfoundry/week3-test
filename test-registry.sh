#!/usr/bin/env bash
# Test: can a grad sign in to GitHub's image registry, download a private
# image from week3-test, and run it?
#
# Run it in Git Bash, from this folder:
#     bash test-registry.sh
#
# You need: Docker Desktop running, and a GitHub token with read:packages.
# Make one here (7 days, only read:packages ticked), then copy it:
#     https://github.com/settings/tokens/new?scopes=read:packages&description=week3-test

IMAGE=ghcr.io/gradsfoundry/week3-test/payments:latest
ok()   { echo "  ✅ $1"; }
fail() { echo "  ❌ $1"; echo; echo "Please send this whole output back."; exit 1; }

echo "== 1. Is Docker running?"
docker info >/dev/null 2>&1 && ok "Docker is running" || fail "Docker isn't running. Start Docker Desktop, wait for 'Engine running', and try again."

echo "== 2. Sign in to the registry (ghcr.io)"
read -r -p "  Your GitHub username: " GH_USER
read -r -s -p "  Paste your token (nothing shows while you paste), then press Enter: " GH_TOKEN; echo
[ -n "$GH_TOKEN" ] || fail "No token pasted."
if echo "$GH_TOKEN" | docker login ghcr.io -u "$GH_USER" --password-stdin >/tmp/login.txt 2>&1; then
  ok "Login Succeeded"
else
  cat /tmp/login.txt; fail "Couldn't sign in. Check the username, and that the token has read:packages."
fi

echo "== 3. Download the private image"
if docker pull "$IMAGE" >/tmp/pull.txt 2>&1; then
  ok "Downloaded $IMAGE"
else
  cat /tmp/pull.txt; docker logout ghcr.io >/dev/null 2>&1; fail "Signed in, but couldn't download the image."
fi

echo "== 4. Run it, and call its health check"
docker rm -f registry-test >/dev/null 2>&1
docker run -d --rm --name registry-test -p 8001:8001 "$IMAGE" >/dev/null || fail "The container didn't start."
sleep 5
HEALTH=$(curl -s http://localhost:8001/health)
docker stop registry-test >/dev/null 2>&1
echo "  /health said: $HEALTH"
case "$HEALTH" in *'"status":"ok"'*) ok "The service ran" ;; *) fail "The service didn't answer its health check." ;; esac

echo "== 5. Clean up"
docker logout ghcr.io >/dev/null 2>&1 && ok "Signed out of ghcr.io"
echo
echo "🎉 All good: a grad can download and run a private image."
echo "Now delete the token: https://github.com/settings/tokens → Delete next to week3-test."
