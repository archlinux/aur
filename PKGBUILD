# Maintainer: Israel Roldan <israel.alberto.rv@gmail.com>
#
# Builds the release tarball of the tag v${pkgver} and installs the
# command line tool, without GTK:
#   - /usr/bin/audiovek
#
# The window is the audiovek-gui package.
#
# Test locally from this directory: `makepkg -si`.
# After changing this file: `makepkg --printsrcinfo > .SRCINFO`.

pkgname=audiovek-cli
pkgver=0.15.2
pkgrel=1
pkgdesc="Control Bose Bluetooth headphones and speakers from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/airvzxf/audiovek"
license=('AGPL-3.0-or-later')
depends=(
    'bluez'
    'gcc-libs'
    'glibc'
)
makedepends=('cargo')
# Called bose-connect-cli up to 0.10.0.
provides=('bose-connect-cli')
conflicts=('bose-connect-cli')
replaces=('bose-connect-cli')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1d40ff6dd0e054b919e1d8821b3aced2026f8d3de2149eacf7343ef7fed8f4f7')

_srcdir="audiovek-${pkgver}"

prepare() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p audiovek-cli
}

check() {
    cd "${_srcdir}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --release -p audiovek -p audiovek-cli
}

package() {
    cd "${_srcdir}"

    install -Dm755 target/release/audiovek -t "${pkgdir}/usr/bin/"

    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
