# Maintainer: agony <27015 at riseup dot net>

pkgname=noca
pkgver=0.0.2
pkgrel=1
pkgdesc='Run computer-use AI agents in sandboxes against desktops, browsers and terminals'
arch=('x86_64' 'aarch64')
url='https://github.com/NVIDIA/NOCA'
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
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
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d34ad2b61cbaff7b36a7c6e9291ae02b900b7a4f3ddd0c19bd846a355685188e')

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

prepare() {
  cd "NOCA-${pkgver}"
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd "NOCA-${pkgver}"
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/NVIDIA/NOCA/internal/buildinfo.Version=${pkgver}" \
    -o noca .
  for shell in bash fish zsh; do
    ./noca completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd "NOCA-${pkgver}"
  _go_env
  # These tests need a git checkout and a build without -trimpath
  go test -skip '^TestRepositoryFileNamesSupportWindows$|^TestTUIRenderCodeRoutesThroughUIFacade$' ./...
}

package() {
  cd "NOCA-${pkgver}"
  install -Dm755 noca -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/noca"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/noca.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_noca"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/cli/README.md "${pkgdir}/usr/share/doc/${pkgname}/cli.md"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
