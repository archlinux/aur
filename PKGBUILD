# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli
pkgver=2.0.0
pkgrel=1
pkgdesc='Command line client for Levelrail, a self-hosted deployment platform'
arch=('x86_64' 'aarch64')
url='https://github.com/glincker/levelrail'
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
checkdepends=('git')
optdepends=('git: check that a commit is pushed and add git remotes'
            'mariadb-clients: open MySQL and MariaDB databases with databases connect --launch'
            'postgresql-libs: open PostgreSQL databases with databases connect --launch'
            'valkey: open Redis and Valkey databases with databases connect --launch'
            'xdg-utils: open previews and the dashboard in a browser')
install=levelrail-cli.install
source=("levelrail-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('37ace5eece7a773e3531b6468f73aeb02e23c1e9723d360aa9c0ff7bcf9dbfbe')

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
  cd "levelrail-${pkgver}"
  _go_env
  go mod download -x -modcacherw
}

build() {
  cd "levelrail-${pkgver}"
  _go_env
  go build -v -ldflags="-linkmode=external -X github.com/glincker/levelrail/internal/version.Version=v${pkgver}" \
    -o levelrail-cli ./cmd/levelrail-cli
  ln -sf levelrail-cli lrail
  for name in levelrail-cli lrail; do
    for shell in bash fish zsh; do
      ./"${name}" completion "${shell}" > "${name}.${shell}"
    done
  done
  ./levelrail-cli docs --format man --out-dir man
}

check() {
  cd "levelrail-${pkgver}"
  _go_env
  # The first test needs a running Docker daemon, the second measures start-up time
  go test -short -skip '^TestRun_Doctor_LocalOnlyWithoutServer$|^TestCLIInitClockWithinBudget$' \
    ./cmd/levelrail-cli ./internal/cliupdate
}

package() {
  cd "levelrail-${pkgver}"
  install -Dm755 levelrail-cli -t "${pkgdir}/usr/bin"
  ln -s levelrail-cli "${pkgdir}/usr/bin/lrail"
  for name in levelrail-cli lrail; do
    install -Dm644 "${name}.bash" "${pkgdir}/usr/share/bash-completion/completions/${name}"
    install -Dm644 "${name}.fish" -t "${pkgdir}/usr/share/fish/vendor_completions.d"
    install -Dm644 "${name}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${name}"
  done
  install -Dm644 man/*.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
