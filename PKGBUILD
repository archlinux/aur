# Maintainer: J.P. Ramackers
# AUR package for Taxi Prijs — standalone Tauri 2 desktop app built from the
# shared client-side React/TypeScript/Vite codebase.
#
# AUR updates mirror the GitHub Release / GitHub Pages flow: on each authorized
# release, compute sha256sums from the actual published tag archive, regenerate
# .SRCINFO with `makepkg --printsrcinfo`, verify `makepkg`, and push to AUR.

pkgname=taxi-prijs
pkgver=0.1.0
pkgrel=1
pkgdesc="Nederlandse taxi-prijscalculator met OpenStreetMap-routeplanner en Google Agenda-afspraakfunctie"
url="https://github.com/vlaktaks/taxi-prijs"
license=('MIT')
arch=('x86_64')
makedepends=('nodejs' 'npm' 'rust' 'pkgconf' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus')
depends=('cairo' 'dbus' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'pango' 'webkit2gtk-4.1')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/vlaktaks/taxi-prijs/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('97bdb4f1335d5e4e834fcd67ee6e2bdd5cd1c086e549c82c563fcbc13fe60ece')

build() {
  cd "${srcdir}/taxi-prijs-${pkgver}"
  npm ci
  npm run tauri build -- --no-bundle
}

package() {
  cd "${srcdir}/taxi-prijs-${pkgver}"

  # Native standalone desktop binary (supports --version).
  install -Dm755 src-tauri/target/release/taxi-prijs "${pkgdir}/usr/bin/${pkgname}"

  # Application icons under hicolor.
  install -Dm644 dist/icon-512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
  install -Dm644 dist/icon-192.png "${pkgdir}/usr/share/icons/hicolor/192x192/apps/${pkgname}.png"
  install -Dm644 dist/icon.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"

  # Desktop entry matching Tauri/Wayland app_id io.github.vlaktaks.taxiprijs.
  install -d "${pkgdir}/usr/share/applications"
  cat > "${pkgdir}/usr/share/applications/io.github.vlaktaks.taxiprijs.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Taxi Prijs
GenericName=Taxi Prijscalculator
Comment=Nederlandse taxi-prijscalculator met routeplanner en Google Agenda-integratie
Exec=/usr/bin/taxi-prijs
Icon=taxi-prijs
Terminal=false
Categories=Utility;Maps;Office;
StartupWMClass=io.github.vlaktaks.taxiprijs
DESKTOP

  # MIT license + vendored SIL OFL 1.1 font licenses.
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 licenses/OFL-JetBrainsMono.txt "${pkgdir}/usr/share/licenses/${pkgname}/OFL-JetBrainsMono.txt"
  install -Dm644 licenses/OFL-PlusJakartaSans.txt "${pkgdir}/usr/share/licenses/${pkgname}/OFL-PlusJakartaSans.txt"
}
