# Maintainer: mutantmonkey <archpkgs@mutantmonkey.mx>
# Contributor: VCalV

pkgname="landrun"
pkgver=0.2.0
pkgrel=1
pkgdesc="Run any Linux process in a secure, unprivileged sandbox using Landlock LSM"
arch=('x86_64')
url="https://github.com/Zouuup/landrun"
license=('MIT')
makedepends=('go')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('83413c6346d9b35a84309ecd8dfa1f42fc71e496544c94b641d18e48c2ea700fdd2f40bceaabb6f565d73f4ddbf42c6531915099b7e09055b1cbec4363bc81df')

build() {
  cd "${pkgname}-${pkgver}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOPATH="${srcdir}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o landrun ./cmd/landrun
}

check() {
  cd "${pkgname}-${pkgver}"
  ./test.sh --keep-binary --no-build
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}" *.md
  install -Dm755 build/landrun "${pkgdir}/usr/bin/${pkgname}"
}
