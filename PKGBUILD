# Maintainer: agony <27015 at riseup dot net>

pkgname=noca-git
pkgver=r139.0807956
pkgrel=1
pkgdesc='Run computer-use AI agents in sandboxes against desktops, browsers and terminals (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/NVIDIA/NOCA'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
checkdepends=('python')
optdepends=('aws-cli-v2: download controller packages from S3'
            'canonical-multipass: create virtual machines'
            'cosign: verify the signature of the agent image'
            'docker: run agent sandboxes'
            'github-cli: authenticate downloads of controller packages'
            'lsof: find the running model router'
            'openssh: relay MCP servers to sandboxes'
            'org.freedesktop.secrets: store credentials in a keyring'
            'xdg-utils: open MCP login pages in a browser')
provides=('noca')
conflicts=('noca')
source=("noca::git+${url}.git")
sha256sums=('SKIP')

_go_env() {
  export HOME="${srcdir}/home"
  export GOPATH="${srcdir}/gopath"
  export GOCACHE="${srcdir}/gocache"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
}

pkgver() {
  cd noca
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd noca
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd noca
  local _version
  _version="$(git describe --tags --match 'v[0-9]*')"
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/NVIDIA/NOCA/internal/buildinfo.Version=${_version#v}" \
    -o noca .
  for shell in bash fish zsh; do
    ./noca completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd noca
  _go_env
  # This test needs a build without -trimpath
  go test -skip '^TestTUIRenderCodeRoutesThroughUIFacade$' ./...
}

package() {
  cd noca
  install -Dm755 noca -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/noca"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/noca.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_noca"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/cli/README.md "${pkgdir}/usr/share/doc/${pkgname}/cli.md"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
