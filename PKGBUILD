# Maintainer: agony <27015 at riseup dot net>

pkgname=2ms
pkgver=5.4.0
pkgrel=1
pkgdesc='Finds secrets in files and on systems like CMS, chats and git'
arch=('x86_64' 'aarch64')
url='https://github.com/checkmarx/2ms'
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
optdepends=('git: scan git repositories')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('392938f0a55a0fcb30c537700d1b0ba37659d09bd52fac045d49e78248e17868')

_go_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export GOPATH="${srcdir}/gopath"
  export GOCACHE="${srcdir}/gocache"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
}

prepare() {
  cd "${pkgname}-${pkgver}"
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd "${pkgname}-${pkgver}"
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/checkmarx/2ms/v5/cmd.Version=${pkgver}" -o 2ms .
  for shell in bash fish zsh; do
    ./2ms completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd "${pkgname}-${pkgver}"
  [[ "$(./2ms --version)" == "2ms version ${pkgver}" ]]
  [[ "$(./2ms filesystem --path pkg/testData/secrets/github-pat.txt --rule Github-Pat --ignore-on-exit results | grep '^totalsecretsfound:')" == 'totalsecretsfound: 3' ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 2ms -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/2ms"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/2ms.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_2ms"
}
