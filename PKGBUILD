# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

pkgbase="interactsh"
pkgname=(
  "${pkgbase}-common"
  "${pkgbase}-client"
  "${pkgbase}-server"
)
pkgver=1.4.1
pkgrel=1
pkgdesc="OOB interaction gathering server and client library"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'x86_64'
)
url="https://github.com/projectdiscovery/${pkgbase}"
license=(
  'MIT'
)
makedepends=(
  'git'
  'go'
)
_pkgsrc="${url##*/}"
source=(
  "${_pkgsrc}::git+${url}.git#tag=v${pkgver}"
)
b2sums=('98eaa682996a3858fd73c879e2bb5080b9a9baf868632f9a534569159255460a4f39ce365d5ffcc2d5f7b3a7ae088fbaee2554a389fa779e4dbb9100638b565e')

prepare() {
  export GOMODCACHE="${srcdir}/go-mod-cache"

  cd "${srcdir}/${_pkgsrc}"
  go mod download -modcacherw -x
  # go mod verify
}

build() {
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOCACHE="${srcdir}/go-cache"
  export GOMODCACHE="${srcdir}/go-mod-cache"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

  cd "${srcdir}/${_pkgsrc}"
  go build -v -o "build/${pkgbase}-client" ./"cmd/${pkgbase}-client"
  go build -v -o "build/${pkgbase}-server" ./"cmd/${pkgbase}-server"
}

check() {
  cd "${srcdir}/${_pkgsrc}"
  go test ./...
}

package_interactsh-common() {
  pkgdesc+=" (common files)"
  arch=(
    'any'
  )

  cd "${srcdir}/${_pkgsrc}"
  install -vDm644 "README.md"  -t "${pkgdir}/usr/share/doc/${pkgbase}"
  install -vDm644 "LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgbase}"
}

package_interactsh-client() {
  pkgdesc+=" (${pkgname##*-})"
  depends+=(
    "${pkgbase}-common>=${pkgver}"
    'glibc'
  )

  cd "${srcdir}/${_pkgsrc}"
  install -vDm755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}

package_interactsh-server() {
  pkgdesc+=" (${pkgname##*-})"
  depends+=(
    "${pkgbase}-common>=${pkgver}"
    'glibc'
  )

  cd "${srcdir}/${_pkgsrc}"
  install -vDm755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
