# Maintainer: David Morais <david@davidmorais.com>
pkgname=gitmoire-bin
pkgver=1.0.2
pkgrel=1
pkgdesc='Gitmoire desktop Git client (official Linux binary)'
arch=('x86_64')
url='https://gitmoire.dev'
license=('LicenseRef-custom')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'libglvnd' 'libxkbcommon' 'mesa' 'openssl' 'git')
provides=("gitmoire=$pkgver")
conflicts=('gitmoire')
options=('!strip' '!debug')
source=('LICENSE'
        "https://github.com/davidsmorais/gitmoire/releases/download/v${pkgver}/gitmoire_${pkgver}_amd64.deb")
sha256sums=('da494c3c925a640d2b372124de3b00140fded0de1aaf2a89501c2c348cc3e817'
            '2879057d30205f8773eb2b67e2607917d8e0bd12ba5611bcd568d21a65a7a679')
package() {
  bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"
  test -x "$pkgdir/usr/bin/gitmoire" || return 1
  ln -s gitmoire "$pkgdir/usr/bin/gitmo"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
