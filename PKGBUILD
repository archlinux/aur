# Maintainer: David Morais <david@davidmorais.com>
pkgname=gitmoire-bin
pkgver=1.1.0
pkgrel=1
pkgdesc='Gitmoire desktop Git client (official Linux binary)'
arch=('x86_64')
url='https://github.com/davidsmorais/gitmoire'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'libglvnd' 'libxkbcommon' 'mesa' 'openssl' 'git')
provides=("gitmoire=$pkgver")
conflicts=('gitmoire')
options=('!strip' '!debug')
source=('LICENSE'
        "https://github.com/davidsmorais/gitmoire/releases/download/v${pkgver}/gitmoire_${pkgver}_amd64.deb")
sha256sums=('267ab8fadb162e0df4382eaa8880237b5cdbaaecec444239d0d7d1c34bf55a87'
            '319a73ccd6c6f819acde4d2a5b3b9b3bc2656c03138e7e4bce7f0c65e34254a4')
package() {
  bsdtar -xf "$srcdir/data.tar.gz" -C "$pkgdir"
  test -x "$pkgdir/usr/bin/gitmoire" || return 1
  ln -s gitmoire "$pkgdir/usr/bin/gitmo"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
