#!/usr/bin/env bash
# Source the pins or run this script with the destination tar path.
# REVISIT(D153): Reassess the remotes if either stops serving the pinned history.
_engine_revision=2b4501a282689792b62e94f3fb30d8f512324fe6
_engine_sha256=def046a420af14407cffc0cb164057356f5d46bf4bb0bcb149a1a7ce917bf5b2
_engine_urls=(
  https://git.outfoxxed.me/quickshell/quickshell.git
  https://github.com/quickshell-mirror/quickshell.git
)

if [[ ${BASH_SOURCE[0]} == "$0" ]]; then
  set -euo pipefail
  [[ $# == 1 ]] || { echo 'Usage: quickshell-source.sh DESTINATION.tar' >&2; exit 2; }
  work=$(mktemp -d "${TMPDIR:-/tmp}/quickshell-source.XXXXXXXX")
  trap 'rm -rf -- "$work"' EXIT
  export HOME="$work" XDG_CONFIG_HOME="$work" GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
  export GIT_TERMINAL_PROMPT=0 GIT_ATTR_NOSYSTEM=1
  unset GIT_ASKPASS SSH_ASKPASS GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS GIT_CONFIG
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_ATTR_SOURCE
  unset GIT_SSL_NO_VERIFY GIT_SSL_CERT GIT_SSL_KEY
  git init -q --bare --template= --object-format=sha1 "$work/git"
  for remote in "${_engine_urls[@]}"; do
    if ! timeout --kill-after=5s 120s git -C "$work/git" \
        -c protocol.allow=never -c protocol.https.allow=always \
        -c http.sslVerify=true -c http.followRedirects=false \
        fetch --depth=1 --no-tags --no-write-fetch-head -- "$remote" "$_engine_revision"; then
      printf 'quickshell-source: fetch failed for %s at %s\n' "$remote" "$_engine_revision" >&2
      continue
    fi
    # The commit supplies the archive timestamps. The prefix and modes are fixed.
    git -C "$work/git" -c tar.umask=0022 archive --format=tar --prefix=quickshell/ "$_engine_revision" >"$work/source.tar"
    sum=$(sha256sum <"$work/source.tar")
    if [[ ${sum%% *} != "$_engine_sha256" ]]; then
      printf 'quickshell-source: SHA-256 mismatch for %s at %s\n' "$remote" "$_engine_revision" >&2
      continue
    fi
    cp -- "$work/source.tar" "$1"
    printf 'quickshell-source: verified %s at %s\n' "$remote" "$_engine_revision" >&2
    exit 0
  done
  exit 1
fi
