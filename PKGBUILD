# Maintainer: agony <27015 at riseup dot net>

pkgname=ghostunnel-git
pkgver=r1945.cbf8c6d
pkgrel=1
pkgdesc='TLS proxy with mutual authentication for securing non-TLS services (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/ghostunnel/ghostunnel'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=('ghostunnel')
conflicts=('ghostunnel')
source=("ghostunnel::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd ghostunnel
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd ghostunnel
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=vendor -modcacherw'
  local version
  version=$(git describe --tags)
  go build -v -ldflags="-linkmode=external -X main.version=${version}" -o ghostunnel .
  ./ghostunnel --help-custom-man > ghostunnel.1
  ./ghostunnel --completion-script-bash > ghostunnel.bash
  ./ghostunnel --completion-script-zsh > ghostunnel.zsh
}

check() {
  cd ghostunnel
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS='-buildvcs=false -mod=vendor -modcacherw'
  # The ACME tests write certmagic storage to XDG_DATA_HOME, ~/.local/share by default
  export XDG_DATA_HOME="${srcdir}/xdg-data"
  go test ./...
}

package() {
  cd ghostunnel
  install -Dm755 ghostunnel -t "${pkgdir}/usr/bin"
  install -Dm644 ghostunnel.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 ghostunnel.bash "${pkgdir}/usr/share/bash-completion/completions/ghostunnel"
  install -Dm644 ghostunnel.zsh "${pkgdir}/usr/share/zsh/site-functions/_ghostunnel"
}
