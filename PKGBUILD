# Maintainer: Yorukai <33402703+yorukai@users.noreply.github.com>

_name=razer-blade-control
_repo=razer-laptop-control-rust
pkgname="${_name}-git"
pkgver=1.0.1.r0.g9189682
pkgrel=1
pkgdesc='BladeControl: daemon, CLI and Synapse-style settings app for Razer laptops (git version)'
arch=('x86_64')
url="https://github.com/yorukai/${_repo}"
license=('GPL-2.0-only')
depends=(
    'dbus'
    'fontconfig'
    'freetype2'
    'hicolor-icon-theme'
    'libx11'
    'libxkbcommon'
    'systemd-libs'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=('clang' 'git' 'pkgconf' 'rust')
provides=("${_name}=${pkgver}" 'razer-laptop-control')
conflicts=("${_name}" 'razer-laptop-control')
options=('!lto')
install="${_name}.install"
source=("${_repo}::git+${url}.git"
        "${_name}.install")
sha256sums=('SKIP'
            'SKIP')

pkgver() {
    cd "${_repo}"
    git describe --long --tags --abbrev=7 --match 'v*' \
        | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g'
}

prepare() {
    cd "${_repo}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_repo}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # FerroUI downloads prebuilt Skia binaries here; set SKIA_BINARIES_URL to use a local copy
    cargo build --release --frozen --workspace
}

package() {
    cd "${_repo}"

    install -Dm755 target/release/razer-cli      "${pkgdir}/usr/bin/razer-cli"
    install -Dm755 target/release/razer-settings "${pkgdir}/usr/bin/razer-settings"
    # The daemon and device list are loaded from this fixed path by upstream
    install -Dm755 target/release/daemon         "${pkgdir}/usr/share/razercontrol/daemon"
    install -Dm644 razer_control_gui/data/devices/laptops.json \
        "${pkgdir}/usr/share/razercontrol/laptops.json"

    install -Dm644 razer_control_gui/data/udev/99-hidraw-permissions.rules \
        "${pkgdir}/usr/lib/udev/rules.d/99-razer-hidraw-permissions.rules"
    install -Dm644 razer_control_gui/data/services/systemd/razercontrol.service \
        "${pkgdir}/usr/lib/systemd/user/razercontrol.service"
    install -Dm644 razer_control_gui/data/gui/razer-settings.desktop \
        "${pkgdir}/usr/share/applications/razer-settings.desktop"
    install -Dm644 assets/logo.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/bladecontrol.svg"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
