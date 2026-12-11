# Maintainer: agony <27015 at riseup dot net>

pkgname=fleet-cli
pkgver=0.17.1
pkgrel=1
pkgdesc='Deploy workloads from Git to large fleets of Kubernetes clusters'
arch=('x86_64' 'aarch64')
url='https://github.com/rancher/fleet'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
conflicts=('fleet' 'fleet-rust-git')
source=("fleet::git+${url}.git#tag=v${pkgver}")
sha256sums=('9a796c3c6691ee2c94f06b5e81c5d680d58616ab46aacc83a79a31abeadf2629')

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
  cd fleet
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd fleet
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/rancher/fleet/pkg/version.Version=v${pkgver} -X github.com/rancher/fleet/pkg/version.GitCommit=$(git rev-parse HEAD)" -o fleet ./cmd/fleetcli
  for shell in bash fish zsh; do
    ./fleet completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd fleet
  _go_env
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  local _pkgs
  mapfile -t _pkgs < <(go list ./... | grep -v -e /e2e -e /integrationtests -e /benchmarks)
  # These TestGetContent subtests expect the resolver to answer "no such host"
  # for the host foo, which fails where DNS is unreachable
  go test -skip '^TestGetContent$/^ensure_panic_doesn.t_occur_when_InsecureSkipVerify_is_set_to_false' "${_pkgs[@]}"
}

package() {
  cd fleet
  install -Dm755 fleet -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/fleet"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/fleet.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_fleet"
}
