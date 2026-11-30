# Maintainer: taotieren <admin@taotieren.com>

pkgname=srmgui
pkgver=2.0.2
pkgrel=1
pkgdesc="GUI tool to switch Rust Cargo registry mirrors, built with GPUI Kit"
arch=($CARCH)
url="https://github.com/ljporljp/srmgui"
license=('MIT')
provides=(${pkgname})
conflicts=(${pkgname})
depends=(
    # alsa-lib
    # fontconfig
    # freetype2
    # gcc-libs
    glibc
    hicolor-icon-theme
    libgcc
    # libx11
    libxcb
    libxkbcommon
    libxkbcommon-x11
    # vulkan-icd-loader
    # wayland
)
makedepends=(
    cargo
    clang
    cmake
    fontconfig
    freetype2
    git
    libx11
    pkgconf
    rust
)
optdepends=(
    'vulkan-driver: GPU rendering (e.g. mesa, nvidia-utils)'
)
backup=()
options=('!debug' '!strip' '!lto')
source=("${pkgname}::git+${url}#tag=v${pkgver}")
sha256sums=('e4e65d622d251105dfbf0cd1d397c008d05f486f11fe9ab2269ebf93f6947949')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgname}"
    export CARGO_HOME="${srcdir}/.cargo"
    export RUSTUP_TOOLCHAIN=stable
    export RUSTFLAGS="--remap-path-prefix=${srcdir}=."
    cargo build --release --locked
}

check() {
    cd "${srcdir}/${pkgname}"
    export CARGO_HOME="${srcdir}/.cargo"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --release --bins --locked
}

package() {
    cd "${srcdir}/${pkgname}"

    install -Dvm755 target/release/${pkgname} "${pkgdir}/usr/bin/${pkgname}"
    install -Dvm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"

    # Desktop entry and icons from upstream packaging.
    install -Dvm644 packaging/linux/${pkgname}.desktop \
        "${pkgdir}/usr/share/applications/${pkgname}.desktop"
    install -Dvm644 assets/logo.png \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
    install -Dvm644 assets/logo.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
    
    # Optional systemd user units for automatic mirror selection.
    install -Dvm644 packaging/linux/${pkgname}.service \
        "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
    install -Dvm644 packaging/linux/${pkgname}.timer \
        "${pkgdir}/usr/lib/systemd/user/${pkgname}.timer"
}
