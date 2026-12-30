# Maintainer: ihipop <ihipop at gmail dot com>
pkgname=pam-fprint-polkit
pkgver=0.1.0
pkgrel=1
pkgdesc="Minimal concurrent fingerprint and password PAM module for polkit-1"
arch=('x86_64' 'aarch64')
url="https://github.com/ihipop/pam-fprint-polkit"
license=('MIT')
depends=('glibc' 'pam' 'systemd-libs' 'fprintd' 'polkit')
makedepends=('pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('fde1b25c10ae9771ae2f7e3f7ed73f24f16000261e7dd75ea96c0a23635aaf77')

build() {
  cd "${pkgname}-${pkgver}"
  make
}

package() {
  cd "${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" PAMDIR="/usr/lib/security" install
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 README.zh-CN.md "${pkgdir}/usr/share/doc/${pkgname}/README.zh-CN.md"
}
