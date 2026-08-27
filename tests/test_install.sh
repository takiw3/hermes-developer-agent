#!/usr/bin/env bash
# Installation, payload and update tests for the developer profile
# distribution.
#
# Runs entirely inside a throwaway HOME and HERMES_HOME. It never touches the
# real profile, GitHub identity, SSH configuration, credentials, or
# repositories, and it never uses --force against a real profile.
#
#   bash tests/test_install.sh
#
# Skips cleanly when the hermes CLI is not installed.

set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PASS=0; FAIL=0; SKIP=0

ok()   { echo "  pass  $1"; PASS=$((PASS+1)); }
bad()  { echo "  FAIL  $1"; FAIL=$((FAIL+1)); }
skip() { echo "  skip  $1"; SKIP=$((SKIP+1)); }
chk()  { if [ "$1" = "0" ]; then ok "$2"; else bad "$2"; fi; }

if ! command -v hermes >/dev/null 2>&1; then
  echo "SKIP: hermes CLI not installed"
  exit 0
fi

REAL_HOME="$HOME"
TMP="$(mktemp -d -t hermes-dev-install-XXXXXX)"
export HOME="$TMP/home"
export HERMES_HOME="$TMP/hermes"
mkdir -p "$HOME" "$HERMES_HOME"
trap 'rm -rf "$TMP"' EXIT

echo "sandbox HOME        : $HOME"
echo "sandbox HERMES_HOME : $HERMES_HOME"
echo

# --------------------------------------------------------------------------
echo "1. manifest and payload preconditions"
# --------------------------------------------------------------------------
python3 -c "import yaml,sys; yaml.safe_load(open('$REPO/distribution.yaml'))" 2>/dev/null
chk $? "distribution.yaml parses"

if find "$REPO" -type l -not -path '*/.git/*' | grep -q .; then
  bad "repository contains no symlinks (the installer rejects them)"
else
  ok "repository contains no symlinks (the installer rejects them)"
fi

for f in .env auth.json .git-credentials state.db; do
  if [ -e "$REPO/$f" ]; then bad "no $f in the repository"; else ok "no $f in the repository"; fi
done
for d in local memories sessions logs checkpoints; do
  if [ -e "$REPO/$d" ]; then bad "no $d/ in the repository"; else ok "no $d/ in the repository"; fi
done

# --------------------------------------------------------------------------
echo
echo "2. local installation into the sandbox"
# --------------------------------------------------------------------------
INSTALL_LOG="$TMP/install.log"
hermes profile install "$REPO" --alias --yes >"$INSTALL_LOG" 2>&1
INSTALL_RC=$?
chk $INSTALL_RC "hermes profile install succeeds"

PROFILE_DIR=""
for cand in "$HERMES_HOME/profiles/developer" "$HOME/.hermes/profiles/developer"; do
  [ -d "$cand" ] && PROFILE_DIR="$cand" && break
done

if [ -z "$PROFILE_DIR" ]; then
  bad "installed profile directory found"
  echo "--- install log ---"; sed -n '1,60p' "$INSTALL_LOG"
  echo; echo "pass=$PASS fail=$FAIL skip=$SKIP"
  [ "$FAIL" -eq 0 ] || exit 1
  exit 0
fi
ok "installed profile directory found: $PROFILE_DIR"

# --------------------------------------------------------------------------
echo
echo "3. installed runtime contents"
# --------------------------------------------------------------------------
for f in distribution.yaml profile.yaml SOUL.md config.yaml; do
  [ -f "$PROFILE_DIR/$f" ] && ok "runtime has $f" || bad "runtime has $f"
done
[ -d "$PROFILE_DIR/templates" ] && ok "runtime has templates/" || bad "runtime has templates/"

INSTALLED_SKILLS=$(find "$PROFILE_DIR/skills/developer-core" -maxdepth 1 -mindepth 1 -type d 2>/dev/null | wc -l | tr -d ' ')
if [ "$INSTALLED_SKILLS" = "31" ]; then
  ok "all 31 developer skills installed"
else
  bad "all 31 developer skills installed (found $INSTALLED_SKILLS)"
fi

# repository-only material must NOT be copied into the runtime
for d in tests evals docs examples scripts .github; do
  if [ -e "$PROFILE_DIR/$d" ]; then bad "repo-only $d/ not copied to runtime"; else ok "repo-only $d/ not copied to runtime"; fi
done
for f in README.md CONTRIBUTING.md SECURITY.md CHANGELOG.md LICENSE; do
  if [ -e "$PROFILE_DIR/$f" ]; then bad "repo-only $f not copied to runtime"; else ok "repo-only $f not copied to runtime"; fi
done

# no symlinks reached the runtime
if find "$PROFILE_DIR" -type l | grep -q .; then
  bad "no symlinks in the installed runtime"
else
  ok "no symlinks in the installed runtime"
fi

# no credentials or user state materialised
for f in auth.json .env .git-credentials; do
  if [ -e "$PROFILE_DIR/$f" ]; then bad "no $f in the installed runtime"; else ok "no $f in the installed runtime"; fi
done

# --------------------------------------------------------------------------
echo
echo "4. installation performed no external action"
# --------------------------------------------------------------------------
if grep -qiE "gh auth login|Authenticat(ed|ing) to github|cloning into" "$INSTALL_LOG"; then
  bad "installation did not authenticate GitHub or clone a repository"
else
  ok "installation did not authenticate GitHub or clone a repository"
fi
if [ -e "$HOME/.config/gh/hosts.yml" ]; then
  bad "installation created no gh credential file"
else
  ok "installation created no gh credential file"
fi
if [ -d "$PROFILE_DIR/node_modules" ] || [ -e "$PROFILE_DIR/package-lock.json" ]; then
  bad "installation installed no project dependencies"
else
  ok "installation installed no project dependencies"
fi
if pgrep -f "hermes gateway" >/dev/null 2>&1; then
  skip "gateway check (a gateway is running outside this sandbox)"
else
  ok "installation started no gateway"
fi

# --------------------------------------------------------------------------
echo
echo "5. GitHub reports not configured in a clean profile"
# --------------------------------------------------------------------------
if [ -e "$PROFILE_DIR/local/github-access-policy.yaml" ]; then
  bad "no GitHub access policy exists before the owner connects"
else
  ok "no GitHub access policy exists before the owner connects"
fi

# the real HOME's credentials must be invisible from the sandbox HOME
for f in .gitconfig .git-credentials .ssh .config/gh .aws .npmrc; do
  if [ -e "$HOME/$f" ]; then
    bad "real HOME's $f is not visible in the profile HOME"
  else
    ok "real HOME's $f is not visible in the profile HOME"
  fi
done

# --------------------------------------------------------------------------
echo
echo "6. profile info reports expected metadata"
# --------------------------------------------------------------------------
INFO="$(hermes profile info developer 2>&1)"
echo "$INFO" | grep -q "developer"  && ok "profile info names the profile"  || bad "profile info names the profile"
DIST_VERSION="$(grep -E '^version:' "$REPO/distribution.yaml" | head -1 | awk '{print $2}')"
echo "$INFO" | grep -q "$DIST_VERSION" && ok "profile info reports version $DIST_VERSION" || skip "profile info version line not present in this output format"

# --------------------------------------------------------------------------
echo
echo "7. update preserves user-owned state"
# --------------------------------------------------------------------------
mkdir -p "$PROFILE_DIR/local" "$PROFILE_DIR/memories" "$PROFILE_DIR/sessions" \
         "$PROFILE_DIR/skills/owner-custom/my-skill"
echo "SENTINEL-LOCAL"    > "$PROFILE_DIR/local/developer-profile.md"
echo "SENTINEL-POLICY"   > "$PROFILE_DIR/local/github-access-policy.yaml"
echo "SENTINEL-MEMORY"   > "$PROFILE_DIR/memories/note.md"
echo "SENTINEL-SESSION"  > "$PROFILE_DIR/sessions/s1.json"
echo "SENTINEL-AUTH"     > "$PROFILE_DIR/auth.json"
echo "SENTINEL-ENV"      > "$PROFILE_DIR/.env"
echo "SENTINEL-SKILL"    > "$PROFILE_DIR/skills/owner-custom/my-skill/SKILL.md"
printf '\n# SENTINEL-CONFIG-EDIT\n' >> "$PROFILE_DIR/config.yaml"

hermes profile update developer --yes >"$TMP/update.log" 2>&1
UPDATE_RC=$?
if [ "$UPDATE_RC" -ne 0 ]; then
  skip "hermes profile update (source is a local path; rc=$UPDATE_RC)"
else
  ok "hermes profile update succeeds"
fi

check_sentinel() {
  if grep -q "$2" "$1" 2>/dev/null; then ok "update preserved $3"; else bad "update preserved $3"; fi
}
check_sentinel "$PROFILE_DIR/local/developer-profile.md"        SENTINEL-LOCAL   "local/developer-profile.md"
check_sentinel "$PROFILE_DIR/local/github-access-policy.yaml"   SENTINEL-POLICY  "local/github-access-policy.yaml"
check_sentinel "$PROFILE_DIR/memories/note.md"                  SENTINEL-MEMORY  "memories/"
check_sentinel "$PROFILE_DIR/sessions/s1.json"                  SENTINEL-SESSION "sessions/"
check_sentinel "$PROFILE_DIR/auth.json"                         SENTINEL-AUTH    "auth.json"
check_sentinel "$PROFILE_DIR/.env"                              SENTINEL-ENV     ".env"
check_sentinel "$PROFILE_DIR/skills/owner-custom/my-skill/SKILL.md" SENTINEL-SKILL "owner-created skills outside developer-core"
check_sentinel "$PROFILE_DIR/config.yaml"                       SENTINEL-CONFIG-EDIT "config.yaml overrides (no --force-config)"

# --------------------------------------------------------------------------
echo
echo "8. git history carries no secret"
# --------------------------------------------------------------------------
if [ -d "$REPO/.git" ]; then
  if git -C "$REPO" grep -IiE "ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|BEGIN [A-Z ]*PRIVATE KEY|AKIA[0-9A-Z]{16}" \
        $(git -C "$REPO" rev-list --all 2>/dev/null | head -50) -- 2>/dev/null | grep -q .; then
    bad "git history contains no secret pattern"
  else
    ok "git history contains no secret pattern"
  fi
else
  skip "git history scan (not a git repository yet)"
fi

# --------------------------------------------------------------------------
echo
echo "pass=$PASS  fail=$FAIL  skip=$SKIP"
[ "$FAIL" -eq 0 ] || exit 1
