# Maintainer: FXS <admin@fxs.life>
pkgname=rustle
pkgver=0.6.1
pkgrel=1
pkgdesc="A modern music player built with Rust and iced, supporting NetEase Cloud Music"
arch=('x86_64')
url="https://github.com/Fei-xiangShi/Rustle"
license=('AGPL-3.0-or-later')
_build_pipewire=true
depends=('alsa-lib')
makedepends=('cargo')
optdepends=(
    'dbus: System tray and MPRIS media controls'
    'ffmpeg: Fallback decoding for local Ogg, Opus and WMA files'
    'pipewire-alsa: Route ALSA playback through PipeWire'
    'pulseaudio-alsa: Route ALSA playback through PulseAudio'
    'vulkan-icd-loader: GPU acceleration'
)
_packages=(-p rustle)
if [[ $_build_pipewire == true ]]; then
    makedepends+=('clang' 'libpipewire')
    optdepends+=('libpipewire: Native device monitoring with a running PipeWire service')
    _packages+=(-p rustle-pipewire)
fi
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('61a6e42ba08a2a74f1b8c83e8eb7730314e2bdab9e395cedd5369baecdd835c1')

prepare() {
    cd "Rustle-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "Rustle-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release "${_packages[@]}" --bins
}

check() {
    cd "Rustle-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen "${_packages[@]}"
}

package() {
    cd "Rustle-$pkgver"

    # Install binary
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    if [[ $_build_pipewire == true ]]; then
        install -Dm755 target/release/rustle-pipewire "$pkgdir/usr/libexec/rustle-pipewire"
    fi

    # Install desktop metadata and icon
    install -Dm644 "packaging/linux/life.fxs.rustle.desktop" \
        "$pkgdir/usr/share/applications/life.fxs.rustle.desktop"
    install -Dm644 "packaging/linux/life.fxs.rustle.metainfo.xml" \
        "$pkgdir/usr/share/metainfo/life.fxs.rustle.metainfo.xml"
    install -Dm644 "assets/icons/icon_256.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/life.fxs.rustle.png"

    # Install license
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
