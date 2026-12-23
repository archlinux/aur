# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

# Maintainer: peippo <christoph.fink@gmail.com>

pkgbase="insv-studio"
pkgname=("insv" "insv-studio")
pkgdesc="View, cut and export Insta360 .insv 360° video"
url="https://github.com/dimkouv/insv-studio/"

pkgver=0.0.4
pkgrel=2

arch=("x86_64" "i686")
license=("GPL-3.0-only")

depends=(
    "alsa-lib"
    "ffmpeg"
    "glibc"
    "hicolor-icon-theme"
    "libgcc"
    "libva"
)
makedepends=(
    "cargo"
    "clang"
)

options=("!lto")

source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=("957a7c13f44761ad9df5863a561002ba003edadb4337cad83f3dc8ee11622e13a35ae8a3c53d951b624ad1f4696f98850a657f6e6ea0ab2ba2d545f61169039e")

prepare() {
    cd "${srcdir}/${pkgbase}-${pkgver}/"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/${pkgbase}-${pkgver}/"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export CFLAGS=
    cargo build --frozen --release --all-features
}

check() {
    cd "${srcdir}/${pkgbase}-${pkgver}/"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package_insv-studio() {
    depends=(
        "alsa-lib"
        "ffmpeg"
        "glibc"
        "hicolor-icon-theme"
        "libgcc"
        "libva"
    )

    cd "${srcdir}/${pkgbase}-${pkgver}/"
    install -Dm 0755 \
        "target/release/insv-studio" \
        "${pkgdir}/usr/bin/insv-studio"

    cd "${srcdir}/${pkgbase}-${pkgver}/packaging/linux/"
    install -Dm 0644 \
        "io.github.dimkouv.InsvStudio.desktop" \
        "${pkgdir}/usr/share/applications/io.github.dimkouv.InsvStudio.desktop"
    install -Dm 0644 \
        "io.github.dimkouv.InsvStudio.mime.xml" \
        "${pkgdir}/usr/share/mime/video/x-insta360-insv.xml"
    install -Dm 0644 \
        "io.github.dimkouv.InsvStudio.metainfo.xml" \
        "${pkgdir}/usr/share/metainfo/io.github.dimkouv.InsvStudio.metainfo.xml"

    cd "${srcdir}/${pkgbase}-${pkgver}/assets/"
    install -Dm 0644 \
        "logo.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.dimkouv.InsvStudio.svg"
    install -Dm 0644 \
        "logo.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/io.github.dimkouv.InsvStudio.png"
}

package_insv() {
    depends=(
        "ffmpeg"
        "glibc"
        "libgcc"
        "libva"
    )

    cd "${srcdir}/${pkgbase}-${pkgver}/"
    install -Dm 0755 \
        "target/release/insv" \
        "${pkgdir}/usr/bin/insv"
}
