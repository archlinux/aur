# Maintainer: agony <27015 at riseup dot net>

pkgname=yutu-git
pkgver=r835.59e2564
pkgrel=1
pkgdesc='CLI, MCP server, and AI agent to automate YouTube workflows (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/eat-pray-ai/yutu'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=('yutu')
conflicts=('yutu')
source=("yutu::git+${url}.git")
sha256sums=('SKIP')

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
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
}

pkgver() {
  cd yutu
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd yutu
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd yutu
  _go_env
  local _date
  _date="$(TZ=UTC git log -1 --date='format-local:%Y-%m-%dT%H:%M:%SZ' --format=%cd)"
  go build -v -ldflags="-linkmode=external \
    -X github.com/eat-pray-ai/yutu/cmd.Version=$(git describe --tags) \
    -X github.com/eat-pray-ai/yutu/cmd.CommitDate=${_date} \
    -X github.com/eat-pray-ai/yutu/cmd.Os=linux \
    -X github.com/eat-pray-ai/yutu/cmd.Arch=$(go env GOARCH)" \
    -o "${srcdir}/build/" .
  for shell in bash fish zsh; do
    "${srcdir}/build/yutu" completion "${shell}" > "${srcdir}/completion.${shell}"
  done
}

check() {
  cd yutu
  _go_env
  go test ./...
}

package() {
  install -Dm755 "${srcdir}/build/yutu" -t "${pkgdir}/usr/bin"
  install -Dm644 "${srcdir}/completion.bash" "${pkgdir}/usr/share/bash-completion/completions/yutu"
  install -Dm644 "${srcdir}/completion.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/yutu.fish"
  install -Dm644 "${srcdir}/completion.zsh" "${pkgdir}/usr/share/zsh/site-functions/_yutu"
}
