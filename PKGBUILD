# Maintainer: fuero <fuerob@gmail.com>
pkgname=kubectl-operator
# renovate: datasource=github-releases depName=operator-framework/kubectl-operator
pkgver=0.6.0
pkgrel=1
pkgdesc='Manage Kubernetes Operators from the command line'
arch=('x86_64' 'aarch64')
url='https://github.com/operator-framework/kubectl-operator'
license=('Apache-2.0')
depends=('kubectl' 'glibc' 'bash')
makedepends=('go')
groups=('kubectl-plugins')
source=("${url}/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha512sums=('837ee89d27de8cdbda5d0fc4df608725ae9de3c0727c6eff6b787645a866183c46138d99466aa2ec74b38c838af319c49eb6de1bbeaf5a04d7ffc8fb50598ef7')
b2sums=('db64cb55b05f9a111e81cccf28adb8bb49fa19a3df2b6cf5bf73939deb4267d530ef651ab552c186879d4c4ca66bc24410cda7d7eaa2a314978be1470f38040a')

build() {
  local _x _commit
  _commit=$(bsdcat "${pkgname}-${pkgver}.tar.gz" | git get-tar-commit-id)
  _x=(
    version="v${pkgver}"
    commit="${_commit:?}"
    date="$(date +%F)"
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
    -ldflags="${_x[*]/#/-X=main.} -linkmode external" \
    -o bin/ \
    ./...
}

check() {
  cd "${pkgname}-${pkgver}"
  go test -short ./...
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 "bin/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  
  for i in *.md
  do
    install -Dm644 "${i}" "${pkgdir}/usr/share/doc/${pkgname}"
  done
}
