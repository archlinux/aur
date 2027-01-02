# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

pkgname=acemusic-v1-flash-bin
pkgver=0.5.0
pkgrel=3
pkgdesc='ACE Music V1 Flash: text to whole songs on your own computer (prebuilt binary)'
arch=('x86_64')
url='https://github.com/ACE-Music/ACE-Music-V1-Flash'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs' 'hicolor-icon-theme' 'curl' 'libnotify' 'xdg-utils')
# Keep the upstream binary byte-for-byte: no strip, no debug subpackage.
options=('!strip' '!debug')
provides=('acemusic')
conflicts=('acemusic')
# The tarball ships the ready `acemusic` program (a native desktop+CLI+service
# in one binary). pkgver and sha256sums are refreshed from the latest
# upstream GitHub release by .github/workflows/update-aur.yml.
source=(
  "acemusic-linux-x86_64.tar.gz::https://github.com/ACE-Music/ACE-Music-V1-Flash/releases/download/v$pkgver/acemusic-linux-x86_64.tar.gz"
  'acemusic.png'
)
sha256sums=(
  '18c667f4dda826b607d6a63b0c9fc77d96eb96348a46732e1e4828f76bf5c960'
  'SKIP'
)

package() {
  install -Dm755 "$srcdir/acemusic" "$pkgdir/usr/bin/acemusic"

  # Launcher for the desktop entry: starts the resident background service
  # (idempotent; reuses one that is already running) and opens its web app at
  # http://127.0.0.1:23765. The browser page itself shows warmup progress, so
  # the launcher never waits on first- or slow-starting backends. An optional
  # per-user ~/.config/acemusic/env file may set ACEMUSIC_PYTHON (a hand-made
  # environment, e.g. the C++ CPU backend) and ACEMUSIC_ARGS (extra flags to
  # `acemusic service start`).
  install -Dm644 /dev/stdin "$pkgdir/usr/bin/acemusic-launcher" <<'EOF'
#!/usr/bin/env sh
# ACE Music V1 Flash: ensure the resident service is running, then open its web app.
log="${TMPDIR:-/tmp}/acemusic-launcher.log"
notify() { command -v notify-send >/dev/null 2>&1 && notify-send -a acemusic "$1" "$2" 2>/dev/null || true; }
url='http://127.0.0.1:23765'
command -v acemusic >/dev/null 2>&1 || { notify 'ACE Music' 'acemusic: command not found'; exit 1; }
# Per-user launch environment (any backend, ACEMUSIC_PYTHON, ...) is optional;
# set -a exports its variables so a child process (acemusic service start) sees them.
if [ -f "$HOME/.config/acemusic/env" ]; then
  set -a
  . "$HOME/.config/acemusic/env"
  set +a
fi
if ! curl -fsS --max-time 2 "$url/api/info" >/dev/null 2>&1; then
  # shellcheck disable=SC2086
  acemusic service start ${ACEMUSIC_ARGS:-} >"$log" 2>&1 &
fi
exec xdg-open "$url"
EOF
  chmod 755 "$pkgdir/usr/bin/acemusic-launcher"

  install -Dm644 "$srcdir/acemusic.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/acemusic.png"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/acemusic.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=ACE Music
GenericName=Music generator
Comment=Text to whole songs on your own computer
Exec=acemusic-launcher
Icon=acemusic
Terminal=false
Categories=Audio;AudioVideo;Music;
StartupNotify=false
EOF
}
