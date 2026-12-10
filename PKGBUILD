# Maintainer: Yorukai <33402703+yorukai@users.noreply.github.com>

_name=razer-blade-control
_repo=razer-laptop-control-rust
pkgname="${_name}-bin"
pkgver=1.2.0
pkgrel=1
pkgdesc='BladeControl: daemon, CLI and Synapse-style settings app for Razer laptops (prebuilt release)'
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
provides=("${_name}=${pkgver}" 'razer-laptop-control')
conflicts=("${_name}" 'razer-laptop-control')
options=('!strip' '!debug')
install="${_name}.install"
_archive="${_repo}-${pkgver}-x86_64-linux"
source=("${_archive}-${pkgrel}.tar.gz::${url}/releases/download/v${pkgver}/${_archive}.tar.gz"
        "${_name}.install")
sha256sums=('bf06d20e3fc8dcccf7b2b83ae1970e0b52f31e57f5b80efdfb2d59bb7c4ac3aa'
            'SKIP')

package() {
    cd "${_archive}"

    install -Dm755 razer-cli      "${pkgdir}/usr/bin/razer-cli"
    install -Dm755 razer-settings "${pkgdir}/usr/bin/razer-settings"
    # The daemon and device list are loaded from this fixed path by upstream
    install -Dm755 daemon         "${pkgdir}/usr/share/razercontrol/daemon"
    install -Dm644 laptops.json   "${pkgdir}/usr/share/razercontrol/laptops.json"

    install -Dm644 99-hidraw-permissions.rules \
        "${pkgdir}/usr/lib/udev/rules.d/99-razer-hidraw-permissions.rules"
    install -Dm644 razercontrol.service \
        "${pkgdir}/usr/lib/systemd/user/razercontrol.service"
    install -Dm644 razer-settings.desktop \
        "${pkgdir}/usr/share/applications/razer-settings.desktop"
    install -Dm644 logo.svg \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/bladecontrol.svg"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
