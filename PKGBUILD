# Maintainer: agony <27015 at riseup dot net>

pkgname=vitess
pkgver=24.0.5
pkgrel=1
pkgdesc='Database clustering system for horizontal scaling of MySQL'
arch=('x86_64')
url='https://github.com/vitessio/vitess'
license=('Apache-2.0')
depends=('glibc' 'bash')
optdepends=('etcd: topology server of the bundled examples')
makedepends=('go')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1979489971e3422437ead3906e9c25af553f5c211d5e53b2a34ae89299b9612d')

_programs=(mysqlctl mysqlctld topo2topo vtaclcheck vtadmin vtbackup vtbench vtclient vtcombo vtctl
           vtctlclient vtctld vtctldclient vtexplain vtgate vtorc vttablet vttestserver zk zkctl zkctld)
_completions=(mysqlctl mysqlctld topo2topo vtaclcheck vtadmin vtbackup vtclient vtcombo vtctld
              vtctldclient vtexplain vtorc vttablet vttestserver zk zkctld)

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
  mkdir -p bin completions
  go build -v -ldflags='-linkmode=external' -o bin "${_programs[@]/#/./go/cmd/}"
  for program in "${_completions[@]}"; do
    for shell in bash fish zsh; do
      "bin/${program}" completion "${shell}" > "completions/${program}.${shell}"
    done
  done
}

check() {
  cd "${pkgname}-${pkgver}"
  [[ "$(bin/vtexplain --version)" == "vtexplain version Version: ${pkgver} "* ]]
  [[ "$(bin/vtexplain --schema 'create table users (id bigint primary key, name varchar(64))' \
    --vschema '{"commerce": {"sharded": false, "tables": {"users": {}}}}' \
    --sql "select id from users where name = 'demo'" 2> /dev/null | grep -F 'commerce/-')" \
    == "1 commerce/-: select id from users where \`name\` = 'demo' limit 10001" ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "${_programs[@]/#/bin/}" -t "${pkgdir}/usr/bin"
  for program in "${_completions[@]}"; do
    install -Dm644 "completions/${program}.bash" "${pkgdir}/usr/share/bash-completion/completions/${program}"
    install -Dm644 "completions/${program}.fish" -t "${pkgdir}/usr/share/fish/vendor_completions.d"
    install -Dm644 "completions/${program}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_${program}"
  done
  install -d "${pkgdir}/usr/share/${pkgname}"
  cp -r --no-preserve=ownership examples "${pkgdir}/usr/share/${pkgname}"
  grep -rlZ '^#!/bin/' "${pkgdir}/usr/share/${pkgname}/examples" | xargs -0 sed -i '1s|^#!/bin/|#!/usr/bin/|'
}
