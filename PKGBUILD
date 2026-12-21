# Maintainer: even <even@localhost>
# Upstream: https://github.com/qufei1993/skills-hub

pkgname=skills-hub-bin
pkgver=1.2.1
pkgrel=1
pkgdesc='Install and sync AI agent skills across coding tools'
arch=(x86_64 aarch64)
url='https://aiskillshub.link'
license=(MIT)
depends=(
  dbus
  desktop-file-utils
  gtk3
  libayatana-appindicator
  webkit2gtk-4.1
  xdg-utils
)
provides=("skills-hub=$pkgver")
conflicts=(skills-hub)
options=(!strip !debug)
source_x86_64=(
  "skills-hub.deb::https://github.com/qufei1993/skills-hub/releases/download/v$pkgver/Skills-Hub-v$pkgver-Linux-x64.deb"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/qufei1993/skills-hub/v$pkgver/LICENSE"
)
source_aarch64=(
  "skills-hub.deb::https://github.com/qufei1993/skills-hub/releases/download/v$pkgver/Skills-Hub-v$pkgver-Linux-arm64.deb"
  "LICENSE-$pkgver::https://raw.githubusercontent.com/qufei1993/skills-hub/v$pkgver/LICENSE"
)
sha256sums_x86_64=(
  '5ff94a9dc3c4febb86096c25bb15a85d61e922b17c80f0c9b1f5a53e392ea781'
  '36f3d88328565cfd61e18002835fec58bdcd69e7c5428d2feb89b4000992d61c'
)
sha256sums_aarch64=(
  '0c7fd6c1d2f5a322a08d58061441436dc53459e37f00c16465f0f2c952823252'
  '36f3d88328565cfd61e18002835fec58bdcd69e7c5428d2feb89b4000992d61c'
)

prepare() {
  mkdir -p "$srcdir/deb"
  bsdtar -xf "$srcdir/skills-hub.deb" -C "$srcdir/deb"
  bsdtar -xf "$srcdir/deb/data.tar.gz" -C "$srcdir/deb"
  rm -f "$srcdir/deb/data.tar.gz" "$srcdir/deb/control.tar.gz" "$srcdir/deb/debian-binary"
}

package() {
  install -Dm755 "$srcdir/deb/usr/bin/app" "$pkgdir/usr/bin/skills-hub"
  install -Dm644 "$srcdir/deb/usr/share/applications/Skills Hub.desktop" \
    "$pkgdir/usr/share/applications/skills-hub.desktop"
  sed -i \
    -e 's/^Exec=app$/Exec=skills-hub/' \
    -e 's/^Icon=app$/Icon=skills-hub/' \
    -e 's/^StartupWMClass=app$/StartupWMClass=skills-hub/' \
    -e 's/^Categories=$/Categories=Development;/' \
    "$pkgdir/usr/share/applications/skills-hub.desktop"

  for _size in 32x32 128x128 256x256@2; do
    install -Dm644 "$srcdir/deb/usr/share/icons/hicolor/$_size/apps/app.png" \
      "$pkgdir/usr/share/icons/hicolor/$_size/apps/skills-hub.png"
  done

  install -Dm644 "$srcdir/LICENSE-$pkgver" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
