# Maintainer: J.P. Ramackers
# AUR package for Pomodoro Timer — a fully client-side Pomodoro web app.
# The package builds the app from source and installs it app-style: a desktop
# entry opens a chrome-less window that serves the built app locally, and the
# app can also be installed as a PWA in the browser.
#
# AUR updates mirror the GitHub Pages release flow: on each release, bump
# pkgver + sha256sums here (and in .SRCINFO) and resubmit to AUR. Do not bump
# the version or resubmit without explicit user instruction.

pkgname=pomodoro-timer-web
pkgver=0.1.3
pkgrel=1
pkgdesc="Fully client-side Pomodoro web app: focus/break timer, tasks, streaks, daily challenge, music player, statistics, settings and shortcuts"
url="https://github.com/vlaktaks/pomodoro-timer"
license=('MIT')
arch=('any')
makedepends=('nodejs' 'npm')
depends=('python')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vlaktaks/pomodoro-timer/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8f3706b9630325d8ac19e7598e1e5881e4bdfb80a379764943c0f1dda1df2564')

build() {
  cd "${srcdir}/pomodoro-timer-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "${srcdir}/pomodoro-timer-${pkgver}"

  # Built static app.
  install -d "${pkgdir}/usr/share/${pkgname}"
  cp -r dist/. "${pkgdir}/usr/share/${pkgname}/"

  # App icon for the desktop entry.
  install -Dm644 dist/icon.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"

  # Desktop entry (appears in the app menu).
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Pomodoro Timer
GenericName=Pomodoro Timer
Comment=Client-side Pomodoro timer with tasks, streaks and statistics
Exec=/usr/bin/pomodoro-timer-web
Icon=pomodoro-timer-web
Terminal=false
Categories=Utility;
StartupWMClass=pomodoro-timer-web
DESKTOP

  # Launcher: serve the built app locally and open it app-style (chrome-less).
  install -d "${pkgdir}/usr/bin"
  cat > "${pkgdir}/usr/bin/${pkgname}" <<'LAUNCH'
#!/usr/bin/env bash
# Serve the built app on localhost and open it in app (chrome-less) mode.
set -euo pipefail
APP_DIR="/usr/share/pomodoro-timer-web"
PORT="${POMODORO_PORT:-4173}"
URL="http://127.0.0.1:${PORT}/"
VERSION="0.1.3"

if [[ "${1:-}" == "--version" || "${1:-}" == "-v" || "${1:-}" == "version" ]]; then
  echo "pomodoro-timer-web ${VERSION}"
  exit 0
fi

# Start a local static server if it is not already running.
if ! curl -sf -o /dev/null "${URL}"; then
  python3 -m http.server "${PORT}" --directory "${APP_DIR}" >/dev/null 2>&1 &
  sleep 0.3
fi

# Open app-style if a chromium-family browser is available, else default browser.
if command -v chromium >/dev/null 2>&1; then
  chromium --app="${URL}" >/dev/null 2>&1 &
elif command -v microsoft-edge >/dev/null 2>&1; then
  microsoft-edge --app="${URL}" >/dev/null 2>&1 &
elif command -v google-chrome >/dev/null 2>&1; then
  google-chrome --app="${URL}" >/dev/null 2>&1 &
else
  xdg-open "${URL}" >/dev/null 2>&1
fi
LAUNCH
  chmod 755 "${pkgdir}/usr/bin/${pkgname}"

  # License.
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}