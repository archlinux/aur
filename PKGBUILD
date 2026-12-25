# Maintainer: Ishan Parihar <ishan@example.com>
# Upstream: https://github.com/browseros-ai/BrowserOS (browserclaw/*)
# Maintenance-free: pkgver() curls latest browserclaw tag; prepare() fetches deb via API
# Dummy git source makes `yay -Syu` with `devel:true` run pkgver() on every Syu.

pkgname=browseros-neo-bin
_pkgname=browserclaw
pkgver=0.54.0.7
pkgrel=1
pkgdesc="BrowserOS neo — AI browser for agents (Chromium 151, binary from browserclaw/* tags, auto-rolling)"
arch=('x86_64')
url="https://github.com/browseros-ai/BrowserOS"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'at-spi2-core' 'atk' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3'
         'libcups' 'libdrm' 'libxcomposite' 'libxdamage' 'libxrandr' 'libxkbcommon'
         'mesa' 'nspr' 'nss' 'pango' 'libx11' 'systemd-libs' 'expat' 'libxcb'
         'sqlite3' 'binutils'
         # shipped ops stack (units + helper scripts in neo-stack.tar.gz)
         'curl' 'python' 'nodejs' 'sqlite' 'socat')
makedepends=('curl' 'jq' 'git')
optdepends=('xdg-utils: open links with xdg-open'
            'libnotify: desktop notifications'
            'apparmor: AppArmor profile at /etc/apparmor.d/browserclaw')
provides=("browseros-neo=${pkgver}" "browserclaw=${pkgver}" "${_pkgname}=${pkgver}")
conflicts=('browseros-neo' 'browserclaw' 'browseros-neo-git')
options=('!strip' '!emptydirs')
install=browseros-neo.install
source=("browseros-neo::git+https://aur.archlinux.org/browseros-neo-bin.git"
        "neo-stack.tar.gz")
sha256sums=('SKIP'
            '99e518de90e4fcb4be12400678b887c5c865c2556e80c7df1c9ecda277e46546')

pkgver() {
  # Resolve the newest browserclaw/* release WITHOUT the GitHub API.
  # The API allows only 60 requests/hour per IP unauthenticated; when that
  # quota is exhausted it returns a JSON error instead of a tag, and the old
  # implementation silently fell back to the hardcoded version. The
  # releases/latest redirect needs no auth and consumes no quota.
  #
  # Fallback chain: redirect -> API (with token if available) -> hardcoded.
  local _tag

  _tag=$(curl -fsSL -o /dev/null -w '%{url_effective}' \
    "https://github.com/browseros-ai/BrowserOS/releases/latest" 2>/dev/null \
    | sed -n 's|.*/tag/browserclaw/v||p')

  if [[ -z "$_tag" ]]; then
    local _hdr=()
    [[ -n "${GH_TOKEN:-}" ]] && _hdr=(-H "Authorization: Bearer $GH_TOKEN")
    _tag=$(curl -fsSL "${_hdr[@]}" \
      "https://api.github.com/repos/browseros-ai/BrowserOS/releases?per_page=20" 2>/dev/null \
      | jq -r '[.[] | select(.tag_name | startswith("browserclaw/"))][0].tag_name' 2>/dev/null \
      | sed 's|^browserclaw/v||')
  fi

  if [[ -n "$_tag" && "$_tag" != "null" ]]; then
    printf "%s" "$_tag"
  else
    printf "%s" "0.50.5"
  fi
}

prepare() {
  # Do NOT construct the asset name from the tag. Upstream tags a release
  # browserclaw/v0.52.0 while shipping BrowserOS_neo_v0.52.1.1_amd64.deb, so
  # the constructed name 404s and the build dies before any download. The
  # asset list is the only authority on what a release actually contains.
  #
  # expanded_assets is an unauthenticated HTML partial, so it costs no API
  # quota (the REST API allows 60 req/hr per IP and rate-limits silently).
  # Fall back to the API for releases whose expanded_assets page the CDN
  # has not cached.
  _hdr=()
  [[ -n "${GH_TOKEN:-}" ]] && _hdr=(-H "Authorization: Bearer $GH_TOKEN")
  _deb=$(curl -fsSL "https://github.com/browseros-ai/BrowserOS/releases/expanded_assets/browserclaw/v${pkgver}" 2>/dev/null \
    | grep -oE 'BrowserOS_neo_v[A-Za-z0-9._]*_amd64\.deb' | sort -V | tail -n1)
  if [[ -z "$_deb" ]]; then
    _deb=$(curl -fsSL "${_hdr[@]}" "https://api.github.com/repos/browseros-ai/BrowserOS/releases/tags/browserclaw%2Fv${pkgver}" 2>/dev/null \
      | jq -r '.assets[].name' 2>/dev/null | grep -E '^BrowserOS_neo_v[A-Za-z0-9._]*_amd64\.deb$' | sort -V | tail -n1)
  fi
  if [[ -z "$_deb" ]]; then
    echo "ERROR: could not resolve the amd64 deb asset for browserclaw/v${pkgver}" >&2
    exit 1
  fi
  echo "==> resolved asset: $_deb"
  # The API lookup is best-effort only: it can be rate-limited. The direct
  # download URLs below always work and are tried first when the API fails.
  _url_api=$(curl -fsSL "${_hdr[@]}" "https://api.github.com/repos/browseros-ai/BrowserOS/releases/tags/browserclaw%2Fv${pkgver}" \
    | jq -r '.assets[] | select(.name=="'"$_deb"'") | .browser_download_url' 2>/dev/null)
  _urls=()
  [[ -n "$_url_api" && "$_url_api" != "null" ]] && _urls+=("$_url_api")
  _urls+=("https://github.com/browseros-ai/BrowserOS/releases/download/browserclaw%2Fv${pkgver}/${_deb}")
  _urls+=("https://github.com/browseros-ai/BrowserOS/releases/download/browserclaw/v${pkgver}/${_deb}")

  if [[ -f "$srcdir/$_deb" ]] && bsdtar -tf "$srcdir/$_deb" >/dev/null 2>&1; then
    echo "Using cached $_deb"
  else
    rm -f "$srcdir"/BrowserOS_neo_*.deb 2>/dev/null || true
    _fetched=0
    for _u in "${_urls[@]}"; do
      echo "Trying $_u ..."
      if curl -fL -o "$srcdir/$_deb" "$_u"; then
        if bsdtar -tf "$srcdir/$_deb" >/dev/null 2>&1; then
          echo "Fetched $_deb successfully"
          _fetched=1
          break
        else
          echo "Not a valid deb, trying next"
          rm -f "$srcdir/$_deb"
        fi
      else
        echo "curl failed, trying next"
        rm -f "$srcdir/$_deb"
      fi
    done
    if [[ $_fetched -eq 0 ]]; then echo "ERROR: Failed to fetch $_deb" >&2; exit 1; fi
  fi
  bsdtar -xf "$srcdir/$_deb" -C "$srcdir"

  # --- runtime smoke test ---------------------------------------------
  # A repacked browser that builds but cannot start is worthless, and the
  # failure is invisible to a build that only compiles. The upstream deb
  # ships a Chromium bundle; if the payload is wrong, truncated, or missing
  # a shared library, the binary either fails to start or prints a linker
  # error. Require that it starts and reports a version.
  #
  # --headless needs no display server, which is what a build sandbox has.
  echo "==> smoke test: launching the packaged browser (headless)"
  local _log="$srcdir/smoke.log"
  # The payload lives in data.tar.zst, which package() unpacks. Extract it
  # here so the binary can be tested.
  if [[ ! -f "$srcdir/data.tar.zst" ]]; then
    echo "SMOKE TEST FAILED: data.tar.zst missing from the extracted deb" >&2
    exit 1
  fi
  local _bin="$srcdir/usr/lib/browserclaw/browserclaw"
  if [[ ! -x "$_bin" ]]; then
    bsdtar -xf "$srcdir/data.tar.zst" -C "$srcdir" || {
      echo "SMOKE TEST FAILED: could not unpack data.tar.zst" >&2
      exit 1
    }
  fi
  if [[ ! -x "$_bin" ]]; then
    echo "SMOKE TEST FAILED: browser binary missing at $_bin" >&2
    exit 1
  fi
  # A missing shared library makes the dynamic loader fail before main().
  if ! ldd "$_bin" 2>/dev/null | grep -q "not found"; then
    :
  else
    echo "SMOKE TEST FAILED: unresolved shared libraries:" >&2
    ldd "$_bin" 2>/dev/null | grep "not found" >&2
    exit 1
  fi

  env -u DISPLAY -u WAYLAND_DISPLAY "$_bin" --headless --version >"$_log" 2>&1 || true
  if ! grep -qiE "chrom(e|ium)|browserclaw|browseros" "$_log"; then
    echo "SMOKE TEST FAILED: the browser did not report a version" >&2
    cat "$_log" >&2
    exit 1
  fi
  echo "==> smoke test passed: $(head -1 "$_log")"
}

package() {
  bsdtar -xf "$srcdir/data.tar.zst" -C "$pkgdir"

  # Ops stack: systemd user units + helper scripts, so a cold install is
  # `yay -S browseros-neo-bin` + one enable command (see browseros-neo.install).
  bsdtar -xf "$srcdir/neo-stack.tar.gz" -C "$pkgdir"
  if [[ -f "$pkgdir/usr/lib/browserclaw/chrome_sandbox" ]]; then chmod 4755 "$pkgdir/usr/lib/browserclaw/chrome_sandbox"; fi
  install -dm755 "$pkgdir/usr/bin"

  # browseros-neo-doctor: user-facing repair tool for sidecar DB/state mismatches.
  # Runs as the launching user (not root). Invoked manually or via wrapper.
  install -Dm755 /dev/stdin "$pkgdir/usr/lib/browserclaw/browseros-neo-doctor.sh" <<'EOF'
#!/bin/sh
# browseros-neo-doctor: Repair sidecar database migration mismatches and stale state.
# Run as the user who will launch browseros-neo.
set -eu

DB="${HOME}/.browserclaw/browserclaw.sqlite"
BIN="/usr/lib/browserclaw/BrowserClawServer/default/resources/bin/browseros-claw-server"
LOCK_DIR="${HOME}/.config/browser-claw/.browseros/BrowserClawServer"

[ -f "$DB" ] || exit 0
[ -f "$BIN" ] || exit 0

# Remove migration rows not present in the current binary
sqlite3 "$DB" "SELECT version FROM seaql_migrations;" 2>/dev/null | while IFS= read -r v; do
  [ -z "$v" ] && continue
  strings "$BIN" 2>/dev/null | grep -aFq "$v" || {
    echo "browseros-neo-doctor: removing unknown migration $v"
    sqlite3 "$DB" "DELETE FROM seaql_migrations WHERE version='$v';" 2>/dev/null || true
  }
done

# Clear stale lock/state that can block sidecar launch
rm -f "$LOCK_DIR/versions" 2>/dev/null || true
rm -rf "$LOCK_DIR/versions" 2>/dev/null || true
# Only clear server.lock if the owning process is dead
if [ -f "$LOCK_DIR/server.lock" ]; then
  _pid=$(cat "$LOCK_DIR/server.lock" 2>/dev/null | tr -d '[:space:]')
  if [ -n "$_pid" ] && [ "$_pid" -gt 0 ] 2>/dev/null; then
    kill -0 "$_pid" 2>/dev/null || {
      echo "browseros-neo-doctor: removing stale server.lock (pid $_pid dead)"
      rm -f "$LOCK_DIR/server.lock" 2>/dev/null || true
    }
  fi
fi
EOF

  # Wrapper that runs pre-flight repair before launching browser
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/browserclaw" <<'EOF'
#!/bin/sh
# browserclaw wrapper: runs pre-flight repair then launches browser.
export LD_LIBRARY_PATH=/usr/lib/browserclaw${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}

# Pre-flight: run doctor as the launching user (no-op if DB/binary absent)
_doctor=/usr/lib/browserclaw/browseros-neo-doctor.sh
if [ -x "$_doctor" ]; then
  "$_doctor" >/dev/null 2>&1 || true
fi

exec /usr/lib/browserclaw/browserclaw "$@"
EOF

  ln -sf /usr/bin/browserclaw "$pkgdir/usr/bin/browseros-neo" 2>/dev/null || true
  ln -sf /usr/bin/browserclaw "$pkgdir/usr/bin/browseros-neo-bin" 2>/dev/null || true

  if [[ ! -f "$pkgdir/usr/share/licenses/${pkgname}/LICENSE" ]]; then
    install -Dm644 /dev/null "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
    echo "AGPL-3.0-only - see https://github.com/browseros-ai/BrowserOS/blob/browserclaw/v${pkgver}/LICENSE" > "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  fi
}