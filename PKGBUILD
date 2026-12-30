# Maintainer: Christian Loitsch <git@3.141.email>
pkgname=atf15xx-fitter
pkgver=1.0.1
pkgrel=1
pkgdesc='Open-source place-and-route fitter for Microchip/Atmel ATF15xx CPLDs'
arch=('x86_64' 'aarch64')
url='https://github.com/close2/atf15xx-fitter'
license=('Apache-2.0' '0BSD')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
optdepends=(
  'yosys: Verilog synthesis front-end'
  'openocd: JTAG SVF programming'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8d1cbcf35a123d51a3238caa8be17312fbf0971fc9ce36d4a5bc5a342f4193d8')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 "target/release/atf15xx-fitter" "${pkgdir}/usr/bin/atf15xx-fitter"
  install -Dm644 "yosys/synth_atf15xx.ys" "${pkgdir}/usr/share/atf15xx-fitter/synth_atf15xx.ys"
  install -Dm644 "yosys/synth_atf15xx.ys" "${pkgdir}/usr/share/atf15xx-fitter/yosys/synth_atf15xx.ys"
  install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "data/LICENSE.prjbureau" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.prjbureau"
}
