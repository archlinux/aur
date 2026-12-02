# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=maccel-dkms
_pkgname=maccel
pkgver=0.6.0
pkgrel=1
_srcdir="${_pkgname}-${pkgver}"
pkgdesc="Mouse acceleration kernel module (DKMS) with a CLI and TUI to tune it"
arch=('x86_64')
url="https://github.com/Gnarus-G/maccel"
license=('GPL-2.0-or-later')
depends=('dkms' 'glibc' 'libgcc')
makedepends=('cargo')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
install=maccel.install
options=('!debug' '!lto')
source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        'maccel.install')
sha256sums=('79d4189df71cc2c9750732c500fe75838d746e77b26e383a656c78e017b260dc'
            '1841dc4e840b1f59338e485081c68d9a3316909fc0ea43bb0374997481cd5ca5')

prepare() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${_srcdir}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin maccel
}

package() {
  cd "${_srcdir}"
  install -Dm644 maccel.sysusers "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
  install -Dm644 dkms.conf "${pkgdir}/usr/src/${_pkgname}-${pkgver}/dkms.conf"
  sed -e "s/@_PKGNAME@/${_pkgname}/" -e "s/@PKGVER@/${pkgver}/" -e "s/@DRIVER_CFLAGS@/''/" \
    -i "${pkgdir}/usr/src/${_pkgname}-${pkgver}/dkms.conf"
  cp -r driver/. "${pkgdir}/usr/src/${_pkgname}-${pkgver}/"
  install -Dm755 target/release/maccel -t "${pkgdir}/usr/bin"
  install -Dm644 udev_rules/99-maccel.rules -t "${pkgdir}/usr/lib/udev/rules.d"
  install -Dm755 udev_rules/maccel_param_ownership_and_resets -t "${pkgdir}/usr/lib/udev"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
