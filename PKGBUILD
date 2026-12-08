# Maintainer: kuro <kuro@kuro.moe>
# Contributor: kuro <kuro@kuro.moe>

pkgname=vicinae-takoba
pkgver=0.3.1
pkgrel=1
pkgdesc="Tofu Extension — Japanese dictionary, translation, TTS, and Anki for Vicinae and Raycast"
arch=('any')
url="https://github.com/kurojs/tofu-extension"
license=('MIT')
depends=('vicinae-bin' 'nodejs' 'npm')
makedepends=('git' 'npm')
source=("tofu-extension-$pkgver.tar.gz::https://github.com/kurojs/tofu-extension/archive/v$pkgver.tar.gz")
sha256sums=('SKIP')
install=takoba.install

build() {
  cd "$srcdir/tofu-extension-$pkgver"
  npm install
  node scripts/copy-shim.js vicinae
  npx vici build -o dist
}

package() {
  cd "$srcdir/tofu-extension-$pkgver"
  install -dm755 "$pkgdir/usr/share/vicinae-takoba"
  cp -a dist/. "$pkgdir/usr/share/vicinae-takoba/"
}
