# Maintainer: Twilight0 <twilight0@vivaldi.net>
pkgname=9router-go
pkgver=1.9.19
pkgrel=1
pkgdesc="Lightweight Go AI API proxy gateway and token saver (drop-in 9Router replacement)"
arch=('x86_64' 'armv7h')
url="https://github.com/luqman-v1/9router-go"
license=('MIT')
makedepends=('go' 'bun')
options=('!strip' '!debug')
backup=('etc/default/9router-go')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/luqman-v1/9router-go/archive/refs/tags/v${pkgver}.tar.gz"
        "9router-go.service"
        "9router-go.default")
sha256sums=('12377210fade005589b927f5e8b5f02c742f8f60d2677f61866f59936289502e'
            'd61f944269d4a7ad648aceee02419d0608d7e219457d33c2015aa1b0b8222b6f'
            '817775a4396e1587a551d21f36e02c1738150d1592c8ac1bc48eb643dfa9462e')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  if [[ ! -f web/dist/index.html ]]; then
    bun web/scripts/web-build.ts
  fi

  export CGO_ENABLED=0
  if [[ "${CARCH}" == "armv7h" ]]; then
    export GOOS=linux
    export GOARCH=arm
    export GOARM=7
  elif [[ "${CARCH}" == "x86_64" ]]; then
    export GOOS=linux
    export GOARCH=amd64
    export GOAMD64=v1
  fi

  local _ver="${pkgver}"
  if [[ -f VERSION ]]; then
    _ver="$(cat VERSION)"
  fi
  go build -trimpath -ldflags="-s -w -X 9router/proxy/internal/updater.CurrentVersion=${_ver}" \
    -o 9router-go ./cmd/9router-go/
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 9router-go "${pkgdir}/usr/bin/9router-go"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/9router-go.service" "${pkgdir}/usr/lib/systemd/system/9router-go.service"
  install -Dm644 "${srcdir}/9router-go.default" "${pkgdir}/etc/default/9router-go"
  install -dm750 "${pkgdir}/var/lib/9router"
}
