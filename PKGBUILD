# Maintainer: fuero <fuerob@gmail.com>
pkgname=kubectl-oomd
# renovate: datasource=github-releases depName=jdockerty/kubectl-oomd
pkgver=0.0.8
pkgrel=1
pkgdesc='kubectl plugin to display the pods and containers which have recently been OOMKilled'
arch=('x86_64' 'aarch64')
url='https://github.com/jdockerty/kubectl-oomd'
license=('Apache-2.0')
depends=('kubectl' 'glibc')
makedepends=('git' 'go')
groups=('kubectl-plugins')
source=("${url}/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha512sums=('ae4fce4c1480865dadb055f5cc3880f2b858ed304e9d86a5555eca9132243c5686e9f59ebd776d02cb66875a54ef7b833eee8284a837e8e7e6be1a3e4636bd86')
b2sums=('f909c5d56c65005f17ded4525d46d3c24b63178659bc2e6387dfd0eee3643cc5772358e9d349d6f9b4ac2c86e27f1f04a6f130b394a4756b1685ed5f93673c78')

build() {
  local _x _commit
  _commit=$(bsdcat "${pkgname}-${pkgver}.tar.gz" | git get-tar-commit-id)
  _x=(
    Version="v${pkgver}"
    Commit="${_commit:?}"
  )

  export CGO_ENABLED=1
  export CGO_LDFLAGS="${LDFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export GOFLAGS="${GOFLAGS} -buildmode=pie -trimpath -modcacherw -mod=readonly"
  export GO111MODULE=on

  # Support -debug package
  if [[ " ${OPTIONS[*]} " =~ " debug " ]]
  then
    export GOFLAGS="${GOFLAGS//-trimpath/}"
    export GOPATH="${srcdir}"
  fi

  cd "${pkgname}-${pkgver}"
  go build -v \
    -buildvcs=false \
    -ldflags="${_x[*]/#/-X=main.} -linkmode=external" \
    -o bin/ \
    ./...
}

check() {
  cd "${pkgname}-${pkgver}"
  go test -short ./...
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 bin/plugin "${pkgdir}/usr/bin/${pkgname}"

  for i in *.md
  do
    install -Dm644 "${i}" "${pkgdir}/usr/share/doc/${pkgname}"
  done
}
