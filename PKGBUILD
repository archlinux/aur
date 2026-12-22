# Maintainer: agony <27015 at riseup dot net>

pkgname=versitygw-git
pkgver=r3357.2571bb0
pkgrel=1
pkgdesc='S3 object storage server for a filesystem (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/versity/versitygw'
license=('Apache-2.0')
depends=('glibc' 'bash')
makedepends=('git' 'go')
provides=('versitygw')
conflicts=('versitygw')
backup=('etc/versitygw.d/example.conf'
        'etc/versitygw.d/example-iam.conf')
source=("versitygw::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd versitygw
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd versitygw
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
}

build() {
  cd versitygw
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
  local version
  version=$(git describe --tags | sed 's/^v//')
  go build -v -ldflags="-linkmode=external -X main.Version=${version}" -o versitygw ./cmd/versitygw
}

check() {
  cd versitygw
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  # TestIntegration listens on the fixed port 127.0.0.1:7070,
  # IPv6_loopback fails on hosts without ::1 on lo
  go test -skip '^TestIntegration$|^TestNewMultiAddrListener$/^IPv6_loopback$' ./...
}

package() {
  cd versitygw
  install -Dm755 versitygw -t "${pkgdir}/usr/bin"
  install -Dm644 extra/versitygw@.service -t "${pkgdir}/usr/lib/systemd/system"
  install -dm700 "${pkgdir}/etc/versitygw.d"
  install -m644 extra/example.conf extra/example-iam.conf -t "${pkgdir}/etc/versitygw.d"
  install -Dm644 extra/versitygw.sh "${pkgdir}/usr/share/bash-completion/completions/versitygw"
  install -Dm644 extra/versitygw.zsh "${pkgdir}/usr/share/zsh/site-functions/_versitygw"
  install -Dm644 extra/versitygw.fish -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
