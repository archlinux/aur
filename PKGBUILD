# Maintainer: jinzhongjia <mail@nvimer.org>

pkgname=qqm
_pkgname=QQMusicApi-rs
pkgver=0.0.5
pkgrel=1
pkgdesc="go-musicfox style QQ Music terminal player with background daemon and MPRIS support"
arch=('x86_64' 'aarch64')
url="https://github.com/jinzhongjia/QQMusicApi-rs"
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs' 'alsa-lib')
makedepends=('rust' 'cargo')
conflicts=('qqm-bin')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a8603275734b77306bb823935d40c9cbb07c94f1ffb2d665382182610c9ba9b1')

prepare() {
    cd "${_pkgname}-${pkgver}"

    export CARGO_HOME="${srcdir}/.cargo"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "${_pkgname}-${pkgver}"

    export CARGO_HOME="${srcdir}/.cargo"
    # aws-lc-sys links a system AWS-LC (Arch: libcrypto-awslc) when pkg-config
    # finds one, adding an undeclared dependency. Always build the bundled copy.
    export AWS_LC_SYS_USE_SYSTEM=0
    export RUSTUP_TOOLCHAIN=stable
    local _sysroot
    _sysroot="$(rustc --print sysroot)"
    export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=${srcdir}/${_pkgname}-${pkgver}=/build/qqm --remap-path-prefix=${srcdir}/.cargo/registry=/cargo-registry --remap-path-prefix=${_sysroot}=/rust-sysroot"
    cargo build --frozen --release -p qqmusic-tui --bin qqm
}

package() {
    cd "${_pkgname}-${pkgver}"

    install -Dm755 "target/release/qqm" "${pkgdir}/usr/bin/qqm"
    install -Dm644 crates/qqmusic-tui/README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
