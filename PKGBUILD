# Maintainer: Christopher Patrick Fair <christopherpatrickfair@gmail.com>
pkgname=culina
pkgver=0.3.1
pkgrel=1
pkgdesc="Native offline desktop recipe manager, meal planner, and YouTube/web recipe importer"
arch=('x86_64' 'aarch64')
url="https://github.com/chrisfair/culina"
license=('GPL-3.0-or-later')
depends=('gtk3' 'webkit2gtk-4.1')
optdepends=(
  'yt-dlp: Fetch YouTube metadata, thumbnails, and captions for YouTube-to-recipe import'
)
makedepends=('go' 'nodejs' 'npm' 'pkgconf')
source=("$pkgname-$pkgver.tar.gz::https://github.com/chrisfair/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0784413332fcff374896c953ae919978e86a1756159a5c4e2cb25b2073d22f92')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -modcacherw"
  make build
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  GOFLAGS="-trimpath -modcacherw" make test
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" PREFIX=/usr install
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
