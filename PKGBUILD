# Maintainer: agony <27015 at riseup dot net>

pkgname=fleet-cli-git
pkgver=r4887.40fd634
pkgrel=1
pkgdesc='Deploy workloads from Git to large fleets of Kubernetes clusters (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/rancher/fleet'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=('fleet-cli')
conflicts=('fleet-cli' 'fleet' 'fleet-rust-git')
source=("fleet-cli::git+${url}.git")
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
  export GOFLAGS='-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw'
}

pkgver() {
  cd fleet-cli
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd fleet-cli
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd fleet-cli
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/rancher/fleet/pkg/version.Version=$(git describe --tags --match 'v*') -X github.com/rancher/fleet/pkg/version.GitCommit=$(git rev-parse HEAD)" -o fleet ./cmd/fleetcli
  for shell in bash fish zsh; do
    ./fleet completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd fleet-cli
  _go_env
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  local _pkgs
  mapfile -t _pkgs < <(go list ./... | grep -v -e /e2e -e /integrationtests -e /benchmarks)
  # These TestGetContent subtests expect the resolver to answer "no such host"
  # for the host foo, which fails where DNS is unreachable
  go test -skip '^TestGetContent$/^ensure_panic_doesn.t_occur_when_InsecureSkipVerify_is_set_to_false' "${_pkgs[@]}"
}

package() {
  cd fleet-cli
  install -Dm755 fleet -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/fleet"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/fleet.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_fleet"
}
