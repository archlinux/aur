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
  'python-huggingface-hub: manage downloaded models with the hf tool'
)
backup=(
  'etc/llamactl/config.yaml'
  'etc/conf.d/llamactl'
)
_srcname="llamactl-${pkgver}"
source=(
  "${_srcname}.tar.gz::https://github.com/lordmathis/llamactl/archive/refs/tags/v${pkgver}.tar.gz"
  'llamactl.service'
  'llamactl.user.service'
  'override-hardened.conf'
  'llamactl.sysusers'
  'llamactl.tmpfiles'
  'llamactl.conf'
  'config.yaml'
)
sha256sums=('530c92704f3d26b7a2542da92a4265fc870513e1e4f3fe772c4d3f433e080637'
            'dee26941560be9233c9b42d0955f74858b8cc22b4c0507c585cafeb6d407b08b'
            '85adb210ca9893010ae09354fc6b8a6900545b05e99e6eee17f7cd0a010673be'
            'e8215d37313513146ab2d28d47ae8c3c79575de129eacf9034d93d1a069869cd'
            '6f7a2d6fb71d58a7cc7ceb319335a582a482a9d822555a136fef934dbf0c4ed3'
            'c4f6b464036131867bba16ccabb4a2b66e460db910fe35ab9b757b9681ef1b2a'
            '0cf55a7959c8077c67964309eb36488c67864ee7986062cde6783a50324dfffb'
            '413f1f5136228aa079219e74c5d5cda72ce941694182461cf53941ca5bf6bf76')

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
  install -Dm644 llamactl.service \
    -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm644 override-hardened.conf \
    -t "${pkgdir}/usr/lib/systemd/system/llamactl.service.d"
  install -Dm644 llamactl.user.service \
    "${pkgdir}/usr/lib/systemd/user/llamactl.service"
  install -Dm644 llamactl.sysusers \
    "${pkgdir}/usr/lib/sysusers.d/llamactl.conf"
  install -Dm644 llamactl.tmpfiles \
    "${pkgdir}/usr/lib/tmpfiles.d/llamactl.conf"
  install -Dm600 llamactl.conf \
    "${pkgdir}/etc/conf.d/llamactl"
  install -Dm640 config.yaml \
    -t "${pkgdir}/etc/llamactl"

  cd "${_srcname}"

  install -Dm755 llamactl \
    -t "${pkgdir}/usr/bin"

  install -Dm644 README.md docs/*.md \
    -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE \
    -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
