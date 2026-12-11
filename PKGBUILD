# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

: "${MAKEPKG_MATLAB_PREFIX:=/opt}"
: "${MAKEPKG_MATLAB_ROOT:=${MAKEPKG_MATLAB_PREFIX}/MATLAB}"

_basename="matlab-mcp-server"
_release="R2020b"
pkgname="${_basename/matlab/matlab-${_release,,}}"
pkgver=0.9.0
pkgrel=1
pkgdesc="Run MATLAB® using AI applications with the official MATLAB MCP Server from MathWorks® (${_release})"
arch=(
  'x86_64' # glnxa64
)
# url="https://www.mathworks.com/products/matlab-mcp-server.html"
_url="https://github.com/matlab/${_basename}"
url="${_url}/tree/v${pkgver}"
license=(
  'BSD-3-Clause'
)
depends=(
  'glibc'
  # "matlab-${_release,,}"
  'sh'
)
makedepends=(
  'go'
  'git'
)
_pkgsrc="${_url##*/}"
source=(
  "${_pkgsrc}::git+${_url}.git#tag=v${pkgver}"
  "${_basename}-versioned.sh"
)
sha256sums=('b4514110dd0c4f3d7980b2afb4d31856220fa5a1a07e2109f7bcba6a19723d46'
            '20330dfd2fcad8909d6d6560c3e90ef4a1e7a8706b0a33c3b2257912430e0ddf')

prepare() {
  export GOMODCACHE="${srcdir}/go-mod-cache"

  cd "${srcdir}"
  sed -e "s|@@MATLAB_ROOT@@|${MAKEPKG_MATLAB_ROOT}|g" \
      -e "s|@@MATLAB_RELEASE@@|${_release}|g" \
      -e "s|@@MATLAB_RELEASE_LOWERCASE@@|${_release,,}|g" \
      -i "${_basename}-versioned.sh"

  cd "${_pkgsrc}"
  go mod download -modcacherw -x
  go mod verify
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
  go build -v -o "build/glnxa64/${_basename}" ./"cmd/matlab-mcp-core-server"
}

check() {
  export MATLAB_MCP_SERVER_BUILD_DIR="${srcdir}/${_pkgsrc}/build"
  export MCP_MATLAB_PATH="${MAKEPKG_MATLAB_ROOT}/${_release}/bin"

  cd "${srcdir}/${_pkgsrc}"
  # go test ./...
  go test ./internal/... ./pkg/... ./tests/testutils/... ./tests/integration/...
}

package() {
  cd "${srcdir}"
  install -vDm755 "${_basename}-versioned.sh" "${pkgdir}/usr/bin/${_basename}-${_release}"

  cd "${_pkgsrc}"
  install -vDm755 "build/glnxa64/${_basename}" "${pkgdir}/usr/lib/${pkgname}/${_basename}"
  install -vDm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -vDm644 "LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
