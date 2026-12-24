# Maintainer: shbernal <shbernal.01@gmail.com>
# Issues and fixes: https://github.com/shbernal/aur-packages

pkgname=opensky-git
pkgver=0.9.13.r1.gcd7a42f
pkgrel=1
pkgdesc='Control your desktop by voice or text'
arch=('x86_64')
url='https://github.com/saadkamal/opensky'
license=('MIT')
depends=('electron' 'python')
makedepends=('asar' 'git' 'npm')
optdepends=(
  'grim: screen capture on Hyprland, niri and Sway'
  'wtype: typing on Hyprland'
  'wlrctl: clicks and scrolling on Hyprland, scrolling on niri and Sway'
  'xorg-xwayland: overlays on Hyprland and GNOME Wayland'
  'wl-clipboard: screenshots on niri and Sway'
  'xdotool: desktop control on X11'
  'python-dbus: accessible controls on X11'
  'python-xlib: window detection on X11'
  'python-gobject: GNOME portal helper'
  'xdg-desktop-portal-gnome: screen sharing and remote input on GNOME'
)
provides=("opensky=${pkgver}")
conflicts=('opensky')
install=opensky.install
source=("opensky::git+${url}.git"
        'opensky.sh'
        'opensky.desktop')
sha256sums=('SKIP'
            'cc35924ffff235885606b549d5e89b08909b6689ef227f3324b6ef660fe68317'
            '132d10240d2727f89b246bbc09f68b5cd92bd2e5e9fe63909a38350c7965b5d5')

pkgver() {
  cd opensky
  git describe --tags --long --abbrev=7 --match 'v[0-9]*' | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/;s/-/./g'
}

prepare() {
  cd opensky
  npm ci --cache "${srcdir}/npm-cache" --omit=dev --ignore-scripts --no-audit --no-fund
}

build() {
  cd opensky

  # Follow upstream's Linux file selection and use system Electron.
  rm -rf bundle
  mkdir bundle
  cp -a app assets package.json node_modules bundle/
  rm -rf bundle/node_modules/{koffi,@koromix,@tesseract.js-data/eng/4.0.0}
  asar pack bundle app.asar --unpack '*.py'
}

check() {
  cd opensky
  test -f app.asar.unpacked/app/gnome-portal.py
  test -f app.asar.unpacked/app/pipewire.py
  node --test test/linux*.test.js test/wayland.test.js
}

package() {
  install -Dm755 opensky.sh "${pkgdir}/usr/bin/opensky"
  install -Dm644 opensky.desktop -t "${pkgdir}/usr/share/applications"

  cd opensky
  install -Dm644 app.asar -t "${pkgdir}/usr/lib/opensky"
  cp -r app.asar.unpacked "${pkgdir}/usr/lib/opensky/"
  install -Dm644 assets/icon.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/opensky.svg"
  install -Dm644 docs/linux.md -t "${pkgdir}/usr/share/doc/opensky"
  install -Dm644 packaging/omarchy/opensky.lua -t "${pkgdir}/usr/share/doc/opensky/omarchy"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
