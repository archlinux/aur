# Maintainer: Schwonder Reismus <schw0reismus@protonmail.com>

pkgname=bananav
_pkgname=BananaV
pkgver=0.4.0
pkgrel=1
pkgdesc='A free and open-source video editor for Windows, macOS and Linux, written in Rust.'
url='https://bananav-editor.github.io/'
license=('GPL-3.0')
makedepends=('git' 'cargo')
depends=('alsa-lib' 'pkgconf' 'clang' 'ffmpeg')
arch=('i686' 'x86_64' 'armv7h' 'aarch64')
source=(${pkgname}-${pkgver}::git+https://github.com/acasoq-web/${_pkgname}.git#tag=v${pkgver}
        update_ffmpeg_to_9.1.patch)
sha256sums=('SKIP'
            '3fbd381dea4b5f9a7f128567baa9f4f2f2b3d2c81bc52298fb0afeee2a8c08e5')

prepare() {
    export RUSTUP_TOOLCHAIN=stable
    cd ${pkgname}-${pkgver}
    patch -p1 -i ../update_ffmpeg_to_9.1.patch
    cargo fetch --target host-tuple
}

build() {
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cd ${pkgname}-${pkgver}
    cargo build --frozen --release --all-features -p ${pkgname}
}

package() {
    cd ${pkgname}-${pkgver}
    install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
    install -Dm644 -t "${pkgdir}/usr/share/applications/" "packaging/linux/${pkgname}.desktop"
    install -Dm644 -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/" "packaging/icons/${pkgname}-icon.svg"
    mv "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}-icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
}
