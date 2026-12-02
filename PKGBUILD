# Maintainer: Mathieu Grenet <mathieu@mgth.fr>

pkgname=meteroscope
pkgver=1.2.0
pkgrel=1
pkgdesc="Measure lengths, angles and areas on images or a live camera / USB microscope feed"
arch=('x86_64')
url="https://github.com/mgth/MeterOscope"
license=('GPL-3.0-or-later')
# The window opens the display's libraries at run time (EGL, Wayland, X11,
# xkbcommon, fontconfig) rather than linking them.
depends=('fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'shared-mime-info'
         'libglvnd' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('xdg-desktop-portal: file dialogs'
            'vulkan-icd-loader: Vulkan rendering'
            'noto-fonts-cjk: Chinese, Japanese and Korean interface')
# clang: libclang, used by bindgen for the V4L2 bindings.
makedepends=('cargo' 'clang' 'linux-api-headers')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bfc348d172b0042c35e24e35b28bc7f5c0da3774b80869c1e5cc991f7734c8a3')

prepare() {
    cd "MeterOscope-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "MeterOscope-$pkgver"
    export CARGO_TARGET_DIR=target
    # Keep $srcdir and the cargo registry out of the binary (panic-location paths).
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=src --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=cargo"
    cargo build --frozen --release -p meteroscope
}

check() {
    cd "MeterOscope-$pkgver"
    export CARGO_TARGET_DIR=target
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=src --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=cargo"
    cargo test --frozen --release --workspace
}

package() {
    cd "MeterOscope-$pkgver"
    install -Dm755 target/release/meteroscope -t "$pkgdir/usr/bin/"
    install -Dm644 packaging/linux/meteroscope.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 packaging/linux/meteroscope-mime.xml "$pkgdir/usr/share/mime/packages/meteroscope.xml"
    local icons="$pkgdir/usr/share/icons/hicolor" s
    install -Dm644 assets/icon/meteroscope.svg -t "$icons/scalable/apps/"
    for s in 16 24 32 48 64 128 256 512; do
        install -Dm644 "assets/icon/meteroscope-$s.png" "$icons/${s}x${s}/apps/meteroscope.png"
        install -Dm644 "assets/icon/meteroscope-$s.png" "$icons/${s}x${s}/mimetypes/application-x-meteroscope.png"
    done
    install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
