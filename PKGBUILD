# Maintainer: kregonia <jiangchenglu2004@gmail.com>

pkgname=babry-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Smart boundary-aware screenshot tool with a graphical workbench for Linux Wayland and X11"
arch=('x86_64')
url="https://github.com/kregonia/babry"
license=('Apache-2.0' 'MIT')
depends=('bash' 'coreutils' 'fontconfig' 'glibc' 'libgcc' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'systemd' 'vulkan-icd-loader'
         'wayland' 'wl-clipboard')
optdepends=('libnotify: desktop notifications'
            'vulkan-driver: Vulkan driver for the graphical workbench'
            'xdg-desktop-portal: file chooser for the graphical workbench'
            'zenity: save-as dialog for pinned images'
            'kdialog: save-as dialog for pinned images')
provides=('babry')
conflicts=('babry')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/babry-amd64-linux-v${pkgver}.tar.gz")
sha256sums_x86_64=('5352c17b30b5e7a558d8063a2140879d2a402b476e2f33e97861ae1cfa73a4ba')

package() {
    local dist="${srcdir}/babry-amd64-linux-v${pkgver}"
    local binary unit license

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
    for license in APACHE MIT; do
        install -Dm644 "${dist}/licenses/gpu-alloc/${license}" \
            "${pkgdir}/usr/share/licenses/${pkgname}/gpu-alloc/${license}"
    done
}
