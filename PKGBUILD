# Maintainer: agony <27015 at riseup dot net>

pkgname=tinyice-git
pkgver=r729.75a64a9
pkgrel=1
pkgdesc='Icecast-compatible streaming server for audio and video (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/DatanoiseTV/tinyice'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go' 'nodejs' 'npm')
provides=('tinyice')
conflicts=('tinyice')
install=tinyice.install
source=("tinyice::git+${url}.git"
        'tinyice.sysusers'
        'tinyice.tmpfiles')
sha256sums=('SKIP'
            '03ccb8a881692e4b49498999087a717b647620c3ce754ed8168376de2194663d'
            'ce5c426ecc09f9c877320a2293a4b60b1bca0b84ee8242f527ab8f9abb85ab0b')

pkgver() {
  cd tinyice
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd tinyice
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
  cd server/frontend
  export npm_config_cache="${srcdir}/npm-cache"
  npm ci
}

build() {
  cd tinyice/server/frontend
  export npm_config_cache="${srcdir}/npm-cache"
  npm run build
  cd ../..
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
  go build -v -ldflags="-linkmode=external -X main.Version=$(git describe --tags)" -o tinyice .
}

check() {
  cd tinyice
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  go test ./...
}

package() {
  install -Dm644 tinyice.sysusers "${pkgdir}/usr/lib/sysusers.d/tinyice.conf"
  install -Dm644 tinyice.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/tinyice.conf"
  cd tinyice
  install -Dm755 tinyice -t "${pkgdir}/usr/bin"
  install -Dm644 packaging/tinyice.service -t "${pkgdir}/usr/lib/systemd/system"
}
