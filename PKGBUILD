# Maintainer: J.P. Ramackers
# AUR package for Pomodoro Timer — a standalone Tauri desktop app with the
# same client-side web/PWA codebase. Builds the native binary from source and
# embeds the frontend, so no local HTTP server or browser is needed.
#
# AUR updates mirror the GitHub Pages release flow: on each release, bump
# pkgver + sha256sums here (and in .SRCINFO) and push to the AUR repository.
# Do not bump the version or resubmit without explicit user instruction.

pkgname=pomodoro-timer-web
pkgver=0.3.0
pkgrel=1
pkgdesc="Standalone desktop Pomodoro timer with tasks, streaks, daily challenge, local music, statistics and shortcuts"
url="https://github.com/vlaktaks/pomodoro-timer"
license=('MIT')
arch=('x86_64')
makedepends=('nodejs' 'npm' 'rust' 'pkgconf' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus')
depends=('cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'pango' 'webkit2gtk-4.1')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vlaktaks/pomodoro-timer/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e74951b488a0af92dc5b8934048ea128d0832eae7f2161ac12590ba272684dd7')

build() {
  cd "${srcdir}/pomodoro-timer-${pkgver}"
  npm ci
  npm run tauri build -- --no-bundle
}

package() {
  cd "${srcdir}/pomodoro-timer-${pkgver}"

  # Native desktop binary (also used for --version).
  install -Dm755 src-tauri/target/release/pomodoro-timer "${pkgdir}/usr/bin/${pkgname}"

  # Application icons for the desktop entry.
  install -Dm644 dist/icon-512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
  install -Dm644 dist/icon-192.png "${pkgdir}/usr/share/icons/hicolor/192x192/apps/${pkgname}.png"

  # Desktop entry; filename and StartupWMClass match the Tauri/GTK app ID.
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/io.github.vlaktaks.pomodoro.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Pomodoro Timer
GenericName=Pomodoro Timer
Comment=Standalone Pomodoro timer with tasks, streaks, statistics and local music
Exec=/usr/bin/pomodoro-timer-web
Icon=pomodoro-timer-web
Terminal=false
Categories=Utility;
StartupWMClass=io.github.vlaktaks.pomodoro
DESKTOP

  # License.
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
