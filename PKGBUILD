# Maintainer: agony <27015 at riseup dot net>

pkgname=nvx-bin
pkgver=0.1.0dev20261223011124+e5d6ef54c000
pkgrel=1
pkgdesc='Cross-platform micro-VM sandbox for agentic workloads (prebuilt)'
arch=('x86_64')
url='https://github.com/microsoft/nvx'
license=('MIT AND GPL-2.0-only')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("nvx=${pkgver}")
conflicts=('nvx')
options=('!strip' '!debug')
source_x86_64=("nvx-${pkgver}-linux-kvm.tar.gz::${url}/releases/download/v${pkgver%%dev*}-dev.${pkgver##*+}/nvx-${pkgver%%dev*}-linux-kvm.tar.gz")
sha256sums_x86_64=('c78bfa3bf2def058e90fbd9a7d35643d844e4bd07fc68e322a54ffdaceb6a030')

package() {
  cd "nvx-${pkgver%%dev*}-linux-kvm"
  install -d "${pkgdir}/usr/lib/${pkgname}" "${pkgdir}/usr/share/licenses"
  cp -a --no-preserve=ownership bin guest provenance LICENSE SHA256SUMS SOURCE-MANIFEST.json THIRD_PARTY_NOTICES.md "${pkgdir}/usr/lib/${pkgname}"
  cp -a --no-preserve=ownership licenses "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/usr/share/licenses/${pkgname}" "${pkgdir}/usr/lib/${pkgname}/licenses"
  ln -s "/usr/lib/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/bin/nvx" "${pkgdir}/usr/bin/nvx"
}
