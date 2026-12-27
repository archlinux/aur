# Maintainer: aaravmaloo
pkgname=apm-desktop-bin
pkgver=12.0.0
pkgrel=1
pkgdesc="Desktop app for APM, the Advanced Password Manager"
arch=('x86_64')
url="https://github.com/apms-org/gui"
license=('GPL-3.0-only')
depends=('alsa-lib' 'at-spi2-core' 'gtk3' 'libnotify' 'libsecret' 'libxss' 'libxtst' 'mesa' 'nss' 'xdg-utils')
provides=('apm-desktop')
conflicts=('apm-desktop')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/APM-$pkgver-linux-amd64.deb")
sha256sums=('9a2f88ef0f7fda482fb0ca22773104bc0a1c6e2e9bb91d06ac23132510473096')
noextract=("APM-$pkgver-linux-amd64.deb")

package() {
  bsdtar -xOf "APM-$pkgver-linux-amd64.deb" data.tar.xz | bsdtar -xJf - -C "$pkgdir"
  chmod 4755 "$pkgdir/opt/APM/chrome-sandbox"
  install -d "$pkgdir/usr/bin"
  ln -s /opt/APM/apm-desktop "$pkgdir/usr/bin/apm-desktop"
}
