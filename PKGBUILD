# Maintainer: Andrea Cattaneo <aur@runme.sh>

pkgname=venturi
_pkgname=Venturi
pkgver=0.8.9
pkgrel=1
pkgdesc="Linux-first, performance oriented minimal video editor"
arch=('x86_64' 'aarch64')
url="https://github.com/VenturiVideo/Venturi"
# MIT: the Silero VAD model embedded in the binary (crates/vv-vad/model).
license=('GPL-3.0-or-later' 'MIT')
# winit/wgpu dlopen() the Wayland, X11, xkbcommon and Vulkan libraries at
# runtime, so namcap reports them as "may not be needed": they are needed.
depends=('glibc' 'gcc-libs' 'ffmpeg' 'alsa-lib' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'libx11' 'vulkan-icd-loader' 'hicolor-icon-theme')
makedepends=('cargo' 'clang' 'pkgconf')
# makepkg's -flto=auto makes aws-lc-sys emit GCC LTO bytecode objects, which
# rust-lld cannot read (undefined symbol: aws_lc_*).
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('813b4e74ac709cfd0e7f2b7171d9c88e4fa384763115dfd1357d4f203bbd1150')

prepare() {
    cd "${_pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build -p vv-app --release --frozen
}

# No check(): the graphics tests need a Vulkan adapter (upstream CI uses
# lavapipe) and SIGSEGV intermittently when run in parallel, so upstream pins
# the whole suite to a single thread (.cargo/config.toml). Too slow and
# fragile for a packaging build.

package() {
    cd "${_pkgname}-${pkgver}"
    install -Dm755 target/release/vv-app "${pkgdir}/usr/bin/vv-app"
    install -Dm644 packaging/appimage/venturi.desktop \
        "${pkgdir}/usr/share/applications/venturi.desktop"
    install -Dm644 packaging/venturi-mime.xml \
        "${pkgdir}/usr/share/mime/packages/venturi.xml"

    # Icon file names must match the Icon=venturi key of the .desktop file,
    # same renaming as upstream's scripts/install-linux.sh.
    local dir size f
    for dir in media/icons/linux/hicolor/*/apps; do
        size="$(basename "$(dirname "$dir")")"
        for f in "$dir"/venturi-video.*; do
            install -Dm644 "$f" \
                "${pkgdir}/usr/share/icons/hicolor/${size}/apps/venturi.${f##*.}"
        done
    done

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 crates/vv-vad/model/LICENSE-silero-vad \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-silero-vad"
}
