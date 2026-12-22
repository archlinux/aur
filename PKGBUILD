# Maintainer: Niko <aurpkgs@niko.lgbt>

_pkgname=nirn-proxy
pkgname=${_pkgname}-git
pkgver=r213.1a5ae4c
pkgrel=1
pkgdesc='Distributed transparent REST proxy for the Discord API'
arch=('x86_64' 'i686' 'aarch64' 'armv7')
url='https://github.com/davfsa/nirn-proxy'
license=('GPL3')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
makedepends=('go>=1.25' 'git')
source=("git+${url}.git"
        'nirn-proxy.conf'
        'nirn-proxy.service')
sha512sums=('SKIP'
            'aef88b627e671155bea7f4d827e6ae6a54555e9e593b8256cf3924969e57e5ba59de4bd8f8ada72a814164606301dcecaed897ffddf0ceab6eaff91520844a1f'
            'cff21909364c33c6d182347ab08f8070518eea85eae645d0ed4432ab70474e5bb6d946d5fc216163d5f208497a09db684f5b5491fb8e62ce4100098d972dbb80')
backup=('etc/conf.d/nirn-proxy.conf')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/${_pkgname}"
  export GOPATH="${srcdir}"
  go mod download -modcacherw
}

build() {
  cd "${srcdir}/${_pkgname}"

  export GOPATH="${srcdir}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

  go build -tags timetzdata -buildvcs=false .
}

package() {
  cd "${srcdir}/${_pkgname}"

  install -Dm755 -t "${pkgdir}/usr/bin" nirn-proxy
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 CONFIG.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 ../nirn-proxy.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 ../nirn-proxy.conf -t "$pkgdir/etc/conf.d/"
}
