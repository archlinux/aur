# Maintainer: Julian Houba <info@craftingdragon.ch>
pkgname=opengrep-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Lightweight static analysis for many languages. Fork of semgrep (binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/opengrep/opengrep"
license=('LGPL-2.1-only')
provides=("opengrep=${pkgver}")
conflicts=('opengrep')
depends=('git' 'ca-certificates')
options=(!strip !debug)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/opengrep/opengrep/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4a4eee642d947521883507b5ff1a9fc9ca2fe59f0b1626566f47a8d151740faa')
sha256sums_x86_64=('c5c4eaa125fb86348107e90faedee4fb8dfcd69b02eede3d035a7dd798e73a74')
sha256sums_aarch64=('135a399a546e555f386dec49fd66ccd4a569245d0e304b0109974c98d97470ca')
source_x86_64=("opengrep_linux_x86_v${pkgver}::https://github.com/opengrep/opengrep/releases/download/v${pkgver}/opengrep_linux_x86")
source_aarch64=("opengrep_linux_aarch64_v${pkgver}::https://github.com/opengrep/opengrep/releases/download/v${pkgver}/opengrep_linux_aarch64")

package() {
  local _binary=opengrep_linux_x86
  [[ "$CARCH" == aarch64 ]] && _binary=opengrep_linux_aarch64
  install -Dm755 "${srcdir}/${_binary}_v${pkgver}" "${pkgdir}/usr/bin/opengrep"
  install -Dm644 "opengrep-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
