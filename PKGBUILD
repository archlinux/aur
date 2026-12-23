# Maintainer: agony <27015 at riseup dot net>

pkgname=zero-git
pkgver=r873.cda89f2
pkgrel=1
pkgdesc='Fast, multi-provider terminal coding agent (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/Twigpine/zero'
license=('MIT')
depends=('glibc')
makedepends=('git' 'go')
optdepends=('agent-browser: browser control'
            'bubblewrap: sandbox for shell commands'
            'git: repository info, plugin and skill installs'
            'poppler: PDF text and rendering of image-only PDFs'
            'tuistory: terminal control')
provides=('zero')
conflicts=('zero')
source=("zero::git+${url}.git")
sha256sums=('SKIP')

_go_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export XDG_CACHE_HOME="${HOME}/.cache"
  export GOPATH="${srcdir}/gopath"
  export GOCACHE="${srcdir}/gocache"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
}

pkgver() {
  cd zero
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd zero
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
}

build() {
  cd zero
  local _version
  _version="$(git describe --tags)"
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/Twigpine/zero/internal/cli.version=${_version#v}" \
    -o build/ ./cmd/zero ./cmd/zero-linux-sandbox
  for shell in bash fish zsh; do
    build/zero completions "${shell}" > "completion.${shell}"
  done
}

check() {
  cd zero
  local _version _zero="${PWD}/build/zero"
  _version="$(git describe --tags)"
  _go_env
  [[ "$("${_zero}" version)" == "zero ${_version#v}" ]]
  cd internal/perfbench/testdata/nav
  GIT_CEILING_DIRECTORIES="${PWD%/*}" "${_zero}" repo-map | grep -q '^  main\.go'
}

package() {
  cd zero
  install -Dm755 build/zero build/zero-linux-sandbox -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/zero"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/zero.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_zero"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
