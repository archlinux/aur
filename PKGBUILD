# Maintainer: Bart Libert <bart plus aur at libert dot email>
_pkgname=melodie
pkgname=${_pkgname}-navidrome
provides=(${_pkgname})
conflicts=(${_pkgname})
pkgver=1.0.1
pkgrel=1
pkgdesc="A Navidrome music player for Linux"
arch=('x86_64')
url="https://github.com/KristenJestin/melodie"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'mpv' 'vulkan-icd-loader' 'wayland')
optdepends=('org.freedesktop.secrets: store the Navidrome login')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('2960201868f1e084e8ddee81807a8eaed091f3c78eef13ac3d332e9dd9c931ae34c0e851e7f9a589a60878bdb93af569b8bcad23b6e0107dac745b5743b0efa5')

prepare() {
    cd "${_pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "${_pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    cd "${_pkgname}-${pkgver}"

    # applications
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${_pkgname}"
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${_pkgname}-desktop"

    # .desktop file
    install -Dm0644 -t "${pkgdir}/usr/share/applications/" "dist/${_pkgname}.desktop"
    install -Dm0644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/" "dist/${_pkgname}.svg"

    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
