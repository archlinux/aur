# Maintainer: Ivan Shapovalov <intelfx@intelfx.name>

pkgname=llamactl
pkgver=0.23.1
pkgrel=1
pkgdesc='Unified management and routing for llama.cpp, MLX and vLLM models with a web dashboard'
arch=('x86_64')
url='https://github.com/lordmathis/llamactl'
license=('MIT')
depends=(
  'glibc'
  'sqlite'
)
makedepends=(
  'go'
  'nodejs'
  'npm'
)
optdepends=(
  'llama-cpp: llama.cpp backend'
  'docker: containerized backends'
)
_srcname="llamactl-${pkgver}"
source=(
  "${_srcname}.tar.gz::https://github.com/lordmathis/llamactl/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=('530c92704f3d26b7a2542da92a4265fc870513e1e4f3fe772c4d3f433e080637')

prepare() {
  cd "${_srcname}"

  go mod download -x -modcacherw

  cd webui
  npm ci --cache "${srcdir}/npm-cache"
}

build() {
  cd "${_srcname}"

  (
    cd webui
    export VITE_APP_VERSION="v${pkgver}"
    npm run build
  )

  local _goldflags=(
    -extldflags "${LDFLAGS}"
    -X "main.version=v${pkgver}-${pkgrel}"
    -X "main.buildTime=$(date -u +%Y-%m-%dT%H:%M:%SZ --date="@${SOURCE_DATE_EPOCH}")"
  )

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"

  go build \
    -trimpath \
    -buildmode=pie \
    -mod=readonly \
    -modcacherw \
    -tags libsqlite3 \
    -ldflags "-linkmode=external ${_goldflags[*]@Q}" \
    -o llamactl \
    ./cmd/server
}

check() {
  cd "${_srcname}"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw -tags=libsqlite3"

  go test \
    ./...
}

package() {
  cd "${_srcname}"

  install -Dm755 llamactl \
    -t "${pkgdir}/usr/bin"

  install -Dm644 README.md \
    -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"

  install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/user/llamactl.service" <<"EOF"
[Unit]
Description=llamactl LLM instance manager

[Service]
Type=exec
ExecStart=/usr/bin/llamactl
Restart=on-failure

[Install]
WantedBy=default.target
EOF
}
