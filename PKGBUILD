# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Emilio Reggi <nag@mailbox.org>

_name=bombadillo
pkgname="${_name}-git"
epoch=1
pkgver=2.4.0.r6.g89affd4
pkgrel=1
pkgdesc="A non-web client for the terminal, supporting Gopher, Gemini and much more."
arch=('x86_64')
url="https://tildegit.org/sloum/bombadillo"
license=('GPL-3.0-only')
provides=("${_name}")
conflicts=("${_name}")
makedepends=('go' 'git')
depends=('glibc')

source=(
  "${_name}"::"git+$url.git"
  "remove-update-desktop-database.patch"
)
sha256sums=('SKIP'
            '1edf9c3874265264b2dad6323691c1ba579d99c5b0af58abcbb9b812614f4365')

pkgver() {
  cd "$_name"
  git describe --long --tags --exclude='*wlicense' \
    | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_name"
  patch --forward --strip=1 --input="${srcdir}/remove-update-desktop-database.patch"
}

build() {
  cd "$_name"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

  make PREFIX=/usr
}

package() {
  cd "$_name"
  make VERSION=$pkgver DESTDIR="$pkgdir" PREFIX=/usr install
}

