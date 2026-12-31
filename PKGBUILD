# Maintainer: Julian Houba <info@craftingdragon.ch>
pkgname=opengrep-bin
pkgver=2.3.0
pkgrel=1
_opengrep_commit=e18bd8098bd95d27f9718058b62a4a7d0403a9d7 #tag=v2.3.0
pkgdesc="Lightweight static analysis for many languages. Fork of semgrep (binary release)"
arch=('x86_64' 'aarch64')
url="https://github.com/opengrep/opengrep"
license=('LGPL-2.1-only')
provides=("opengrep=${pkgver}")
conflicts=('opengrep')
depends=('git' 'ca-certificates')
options=(!strip !debug)
source=("opengrep-${pkgver}.LICENSE::https://raw.githubusercontent.com/opengrep/opengrep/${_opengrep_commit}/LICENSE")
sha256sums=('20c17d8b8c48a600800dfd14f95d5cb9ff47066a9641ddeab48dc54aec96e331')
sha256sums_x86_64=('d4bbf1f13eb9d56aca7b4d61a1976fa81008bfe948745852c9d42f93053e9f07')
sha256sums_aarch64=('421c14870117f5d49d39ff9b0b1104a66b43ab377b7f6e314ad39271fd1d48cd')
source_x86_64=("opengrep_linux_x86_v${pkgver}::https://github.com/opengrep/opengrep/releases/download/v${pkgver}/opengrep_linux_x86")
source_aarch64=("opengrep_linux_aarch64_v${pkgver}::https://github.com/opengrep/opengrep/releases/download/v${pkgver}/opengrep_linux_aarch64")

package() {
  local _binary=opengrep_linux_x86
  [[ "$CARCH" == aarch64 ]] && _binary=opengrep_linux_aarch64
  install -Dm755 "${srcdir}/${_binary}_v${pkgver}" "${pkgdir}/usr/bin/opengrep"
  install -Dm644 "${srcdir}/opengrep-${pkgver}.LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
