# Maintainer: Antoine Lubineau <antoine@lubignon.info>
pkgname=tcpulse
pkgver=0.9.2
pkgrel=1
pkgdesc="A TCP/UDP load generator that provides fine-grained, flow-level control in Go"
arch=('x86_64')
url="https://github.com/yuuki/tcpulse"
license=('Apache-2.0')
makedepends=('git' 'go')
source=("${pkgname}::git+${url}#tag=v${pkgver}")
b2sums=('cc87884d0597be1f2873b789b5b058a7c32a17064d647b2d4d27b9ff5727eda568a15ad8034c9a0c279c4246abc5cdbf9251da2bd006fbc85f949c218bf530aa')

build() {
  cd "${srcdir}/${pkgname}"
  go build -o tcpulse .
}

package() {
  install -D -m 0755 -t "${pkgdir}/usr/bin" "${srcdir}/${pkgname}/${pkgname}"
}
