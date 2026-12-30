# Maintainer: Christian Loitsch <git@3.141.email>
pkgname=atf15xx-fitter-bin
pkgver=1.0.1
pkgrel=1
pkgdesc='Open-source place-and-route fitter for Microchip/Atmel ATF15xx CPLDs (prebuilt static binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/close2/atf15xx-fitter'
license=('Apache-2.0' '0BSD')
depends=()
optdepends=(
  'yosys: Verilog synthesis front-end'
  'openocd: JTAG SVF programming'
)
provides=('atf15xx-fitter')
conflicts=('atf15xx-fitter')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/atf15xx-fitter-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${url}/releases/download/v${pkgver}/atf15xx-fitter-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('d788545ff206a5da409cf99d25a5cded69cf4ea3cfa2921bfe3a532bb0d3e121')
sha256sums_aarch64=('98dad2f7997a1236833d17803d4fa179cb64ad6b13d61ba2832076539eae7843')

package() {
  local _triple="${CARCH}-unknown-linux-musl"
  local _dir="${srcdir}/atf15xx-fitter-${pkgver}-${_triple}"

  install -Dm755 "${_dir}/atf15xx-fitter" "${pkgdir}/usr/bin/atf15xx-fitter"
  install -Dm644 "${_dir}/yosys/synth_atf15xx.ys" "${pkgdir}/usr/share/atf15xx-fitter/synth_atf15xx.ys"
  install -Dm644 "${_dir}/yosys/synth_atf15xx.ys" "${pkgdir}/usr/share/atf15xx-fitter/yosys/synth_atf15xx.ys"
  install -Dm644 "${_dir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "${_dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_dir}/LICENSE.prjbureau" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.prjbureau"
}
