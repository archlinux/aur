# Maintainer: kregonia <jiangchenglu2004@gmail.com>

pkgname=babry-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Smart boundary-aware screenshot tool with a graphical workbench for Linux Wayland and X11"
arch=('x86_64')
url="https://github.com/kregonia/babry"
license=('Apache-2.0')
depends=('bash' 'coreutils' 'fontconfig' 'glibc' 'libgcc' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'systemd' 'wayland' 'wl-clipboard')
optdepends=('libnotify: desktop notifications'
            'xdg-desktop-portal: file chooser for the graphical workbench'
            'zenity: save-as dialog for pinned images'
            'kdialog: save-as dialog for pinned images')
provides=('babry')
conflicts=('babry')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/babry-amd64-linux-v${pkgver}.tar.gz")
sha256sums_x86_64=('74e3bf709648111b363fcd9bb171f40fc673558639c6200e0fe81d92bd9db51d')

package() {
    local dist="${srcdir}/babry-amd64-linux-v${pkgver}"
    local binary unit

    # Keep both executables beside the upstream memory-limited launcher.
    for binary in babry babry-gui; do
        install -Dm755 "${dist}/bin/${binary}" "${pkgdir}/usr/lib/babry/${binary}"
    done
    install -Dm755 "${dist}/babry-launch" "${pkgdir}/usr/lib/babry/babry-launch"
    install -d "${pkgdir}/usr/bin"
    ln -s ../lib/babry/babry-launch "${pkgdir}/usr/bin/babry"

    for unit in babry.slice babry-background.slice; do
        install -Dm644 "${dist}/systemd/${unit}" "${pkgdir}/usr/lib/systemd/user/${unit}"
    done
    install -Dm644 "${dist}/io.github.kregonia.Babry.desktop" \
        "${pkgdir}/usr/share/applications/io.github.kregonia.Babry.desktop"
    install -Dm644 "${dist}/babry-mark.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.kregonia.Babry.svg"
    install -Dm644 "${dist}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "${dist}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${dist}/licenses/gpui/LICENSE-APACHE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/gpui/LICENSE-APACHE"
}
