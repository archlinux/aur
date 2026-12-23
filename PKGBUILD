# Maintainer: Leonardo Berbert <leo4berbert@gmail.com>

pkgname=framely
# NOTE: o workflow do AUR (.github/workflows/aur.yml) define pkgver e sha256sums a partir da
# tag da release; edite à mão só para um teste local.
pkgver=0.3.3
pkgrel=1
pkgdesc="Captura, anotação e gravação de tela para X11 e Wayland (niri, GNOME, KDE, wlroots)"
arch=('x86_64' 'aarch64')
url="https://github.com/leoberbert/framely"
license=('MIT')
# A janela usa X11/XWayland com OpenGL, carregados em tempo de execução.
depends=('glibc' 'gcc-libs' 'libx11' 'libxi' 'libglvnd' 'fontconfig' 'hicolor-icon-theme')
makedepends=('cargo')
# Os testes do gravador capturam uma tela X real.
checkdepends=('xorg-server-xvfb')
optdepends=(
    'wl-clipboard: área de transferência no Wayland'
    'xclip: área de transferência no X11'
    'grim: captura de tela em compositores wlroots'
    'spectacle: captura de tela no KDE Plasma (Wayland)'
    'cups: impressão (lp, lpstat)'
    'wf-recorder: gravação de tela no Wayland (niri, sway, Hyprland)'
    'libpulse: áudio do gravador de tela (parecord, pactl)'
    'libcanberra: som ao capturar'
    'xdg-utils: abrir pastas e links'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ef1dee1bc35da5136b0222543bb82f84b3a3723264e5c370de1fac2948d86f2b')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    xvfb-run -a cargo test --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/framely "$pkgdir/usr/bin/framely"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"

    install -Dm644 packaging/framely.desktop -t "$pkgdir/usr/share/applications"
    local size
    for size in 512 256 128 64 48 32 16; do
        install -Dm644 "packaging/icons/hicolor/${size}x${size}/apps/framely.png" \
            -t "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    done
    install -Dm644 packaging/icons/hicolor/scalable/apps/framely.svg \
        -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
}
