# Maintainer: deadnews <deadnewsgit@gmail.com>

name="picbook"
pkgname="${name}-bin"
pkgver="0.1.0"
pkgrel=1
pkgdesc="Minimal image and comic book viewer"
arch=("x86_64")
url="https://github.com/deadnews/picbook"
license=("MIT")
provides=("${name}")
conflicts=("${name}")
depends=("libxkbcommon" "vulkan-icd-loader" "wayland")
options=("!strip")

source_x86_64=("${name}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver//_/-}/${name}-x86_64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=('a9caec2e3c4ce77df98bf33d74ebb23aee6906590ef6bece5a0d52c009828cba')

package() {
    install -Dm755 "${srcdir}/${name}" "${pkgdir}/usr/bin/${name}"
    install -Dm644 "${srcdir}/${name}.desktop" "${pkgdir}/usr/share/applications/${name}.desktop"
    install -Dm644 "${srcdir}/${name}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${name}.svg"
}
