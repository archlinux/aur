# Maintainer: Christopher Fair <christopherpatrickfair@gmail.com>
pkgname=bdm
pkgver=0.2.5
pkgrel=1
pkgdesc="Best Display Manager - GTK4/Wayland/X11 display manager with Lua plugins and wscreensavers support"
arch=('x86_64')
url="https://github.com/chrisfair/bdm"
license=('GPL-3.0-or-later')
install=bdm.install
depends=('gtk4' 'gtk4-layer-shell' 'pam' 'systemd-libs' 'wscreensavers')
makedepends=('cargo' 'pkgconf')
optdepends=(
    'hyprland: default Wayland compositor for hosting bdm-greeter'
    'cage: lightweight alternative Wayland compositor for bdm-greeter'
    'xorg-xinit: X11 desktop session support'
)
backup=(
    'etc/bdm/config.lua'
    'etc/bdm/greeter-hyprland.conf'
    'etc/bdm/greeter-hyprland.lua'
    'etc/pam.d/bdm'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/chrisfair/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c6d556f1dd35e492e30b377158a60ea53af9426719811100569b65b4a499b8c2')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --workspace --release --locked
}

check() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --workspace --locked
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make install PREFIX=/usr DESTDIR="${pkgdir}"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
