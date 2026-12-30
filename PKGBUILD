pkgname=skwd-deck-steamworks
pkgver=1.0.1
pkgrel=1
pkgdesc='Optional Steam Client Workshop backend for Skwd Deck'
arch=(x86_64)
url='https://github.com/liixini/skwd-wall'
license=(LicenseRef-Proprietary)
depends=(gcc-libs glibc skwd-deck)
makedepends=(cargo lld)
optdepends=('steam: running Steam client used by the backend')
options=(!debug !lto)
source=("$pkgname-1.0.1.tar.xz::https://github.com/liixini/skwd-wall/releases/download/v1.0.1/skwd-deck-steamworks-x86_64-1.0.1.tar.xz")
sha256sums=('8cc987e2fc75935d3dc9b17a2f12a0edf9704190c90d7fd8eec8ba83f3f3f1fc')

build() {
  cd "$pkgname-1.0.1"
  export CARGO_PROFILE_RELEASE_STRIP=symbols
  export SKWD_USE_LLD=1
  ./distribution/build.sh steamworks
}

package() {
  cd "$pkgname-1.0.1"
  ./distribution/install.sh steamworks "$pkgdir"
}
