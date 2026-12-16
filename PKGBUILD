PACKAGER="Laurent Brock <incognito0135@protonmail.com>"

pkgname=mistral-vibe-desktop-native-electron
pkgver=1.12.0
pkgrel=1
pkgdesc='Desktop client for Mistral Vibe (system Electron, updates via pacman)'
arch=('x86_64')
url='https://mistral.ai/products/vibe/'
license=('LicenseRef-Proprietary')
depends=(
  'electron'
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'libdrm'
  'libnotify'
  'libsecret'
  'libxkbfile'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=(
  'xdotool: window automation features'
)
conflicts=('mistral-vibe-desktop-bin')
source=("https://storage.googleapis.com/mistralai-ci-desktop-app/vibe-${pkgver}-amd64-linux.deb")
sha256sums=('46177d597a8cf7cddc6f0a5adbcdc24b214d4bfce06ce5d524934633c2abdbc0')
options=(
	!strip
	!debug
)

prepare() {
  bsdtar -xf "$srcdir/vibe-${pkgver}-amd64-linux.deb"
  bsdtar -xf "$srcdir/data.tar."*
}

package() {
  install -dm755 "$pkgdir/opt/Vibe"
  cp -r "$srcdir/opt/Vibe/resources" "$pkgdir/opt/Vibe/"

  rm -f "$pkgdir/opt/Vibe/resources/app-update.yml"
  rm -rf "$pkgdir/opt/Vibe/resources/app.asar.unpacked/node_modules/node-pty/deps/winpty"

  install -dm755 "$pkgdir/usr/bin"
  printf '#!/bin/sh\nexec electron /opt/Vibe/resources/app.asar "$@"\n' \
    > "$pkgdir/usr/bin/le-chat-desktop"
  chmod 755 "$pkgdir/usr/bin/le-chat-desktop"

  install -dm755 "$pkgdir/usr/share/applications"
  if compgen -G "$srcdir/usr/share/applications/*.desktop" > /dev/null; then
    for desktop in "$srcdir"/usr/share/applications/*.desktop; do
      sed 's|^Exec=.*|Exec=le-chat-desktop %U|' "$desktop" \
        > "$pkgdir/usr/share/applications/$(basename "$desktop")"
    done
  else
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$pkgname.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Le Chat
Exec=le-chat-desktop %U
Icon=le-chat-desktop
Categories=Network;
EOF
  fi

  if [ -d "$srcdir/usr/share/icons" ]; then
    install -dm755 "$pkgdir/usr/share/icons"
    cp -r "$srcdir/usr/share/icons/." "$pkgdir/usr/share/icons/"
  fi

  if [ -f "$srcdir/usr/share/doc/vibe/changelog.gz" ]; then
    install -Dm644 "$srcdir/usr/share/doc/vibe/changelog.gz" \
      "$pkgdir/usr/share/doc/$pkgname/changelog.gz"
  fi

  install -Dm644 "$srcdir/opt/Vibe/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm644 "$srcdir/opt/Vibe/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
