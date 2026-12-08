# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=bibata-material-cursor-theme-bin
pkgver=1.6.0
pkgrel=1
pkgdesc="Bibata cursor themes using Material Design 3's tonal color system"
arch=('any')
url="https://github.com/SakibShahariar/material-bibata-cursor"
license=('MIT')
depends=('adwaita-cursors')
provides=("${pkgname%-bin}" 'bibata-cursor-theme')
conflicts=("${pkgname%-bin}")
options=('!strip')
source=("$url/releases/download/v$pkgver/bibata-material-dark-v$pkgver.tar.gz"
       "$url/releases/download/v$pkgver/bibata-material-light-v$pkgver.tar.gz"
        "LICENSE-upstream::https://raw.githubusercontent.com/SakibShahariar/material-bibata-cursor/refs/tags/v$pkgver/LICENSE")
sha256sums=('b2cb51a7e78feed120185c5311e93b6665b5cb7e50378e35524bba39e07a1ec3'
            '3a94b13380652eaf84e916c8f457e454430636005568d5cf1e180bd0d1cc5f0a'
            'f2088b19938f1e5a3e1049cf141130b410af889526c118898b80be581d7d926d')

package() {
  install -d "$pkgdir/usr/share/icons"
  cp -a "bibata-material-dark-v$pkgver"/* "$pkgdir/usr/share/icons/"
  cp -a "bibata-material-light-v$pkgver"/* "$pkgdir/usr/share/icons/"

  install -Dm644 "$srcdir/LICENSE-upstream" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
