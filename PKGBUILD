pkgbase='isc-stork'
pkgname=('isc-stork-agent' 'isc-stork-server')
pkgver='2.7.0'
pkgrel='1'
arch=('any')
conflicts=('stork-agent' 'stork-server')
url='https://gitlab.isc.org/isc-projects/stork'
license=('MPL2')
depends=()
makedepends=('go' 'java-runtime' 'nodejs' 'protoc-gen-go' 'protoc-gen-go-grpc' 'python' 'rake' 'sed' 'tar' 'unzip' 'wget')
backup=('etc/stork/agent.env' 'etc/stork/server.env')
_repo='stork'
source=(
  "https://downloads.isc.org/isc/${_repo}/${pkgver}/${_repo}-${pkgver}.tar.gz"
  "isc-stork-agent.sysuser"
  "isc-stork-server.sysuser"
)
  # "https://gitlab.isc.org/isc-projects/${_repo}/-/archive/v${pkgver}/${_pkg}.tar.gz"
sha512sums=(
  '4082a71f6fb692b3174faa60325cdeb63de82a30563303e93b9b85edb3beca894b7c42109a4d4153ecd00e03df89bc8ef9e938c4c2e32ea8a0ca1d4d1a37a44d'
  '5a1ff88f2e64db884696c7c86aa0d119caa9a7ae3dd0d9ab9c750281353100af7f96ff0af642489002e2d01fa623fd173762078b27b9caf5e7f4aacee08eea48'
  '7bc58bdea15aebe457bebb2fb69d5ac4585e5dc6f5697e41f446860d418601ae9652a886f81b2e0d7c085ee643395d3aeabf88bdacbb3d1e41464162f17ab9dd'
)

build() {
  tar -xzf "${_repo}-${pkgver}.tar.gz"
  cd "${_repo}-${pkgver}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -ldflags=-linkmode=external -mod=readonly -modcacherw -trimpath'
  rake build:agent
  rake build:server
  cd ..
}

package_isc-stork-agent() {
  pkgdesc="The agent that monitors ISC BIND 9 DNS, ISC Kea DHCP, PowerDNS, and other services, as part of ISC Stork."
  cd "${_repo}-${pkgver}"
  rake install:agent DEST="${pkgdir}"
  mv "${pkgdir}/lib" "${pkgdir}/usr"
  install -Dm644 "${srcdir}/${pkgname}.sysuser" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  cd ..
}

package_isc-stork-server() {
  pkgdesc="A dashboard for ISC BIND 9 DNS, ISC Kea DHCP, PowerDNS, and other services, as part of ISC Stork."
  cd "${_repo}-${pkgver}"
  rake install:server DEST="${pkgdir}"
  mv "${pkgdir}/lib" "${pkgdir}/usr"
  mkdir -p "${pkgdir}/usr/share"
  install -Dm644 "${srcdir}/${pkgname}.sysuser" "${pkgdir}/usr/lib/sysusers.d/${pkgname}.conf"
  cd ..
}
