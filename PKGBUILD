# Maintainer: deadnews <deadnewsgit@gmail.com>

name="picbook"
pkgname="${name}-bin"
pkgver="0.2.0"
pkgrel=1
pkgdesc="Minimal image and comic book viewer"
arch=("x86_64" "aarch64")
url="https://github.com/deadnews/picbook"
license=("MIT")
provides=("${name}")
conflicts=("${name}")
depends=("libxkbcommon" "vulkan-icd-loader" "wayland")
options=("!strip")

source_x86_64=("${name}-x86_64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver//_/-}/${name}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${name}-aarch64-unknown-linux-gnu.tar.gz::${url}/releases/download/v${pkgver//_/-}/${name}-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=('44879021ae2482784d95068071a75c61443563ae0110753a12ea2cff013d4aa7')
sha256sums_aarch64=('2cf1b543dfecb29ba991e87e11064f82511ac4f6126fece9748816f8a4ea059c')

package() {
    install -Dm755 "${srcdir}/${name}" "${pkgdir}/usr/bin/${name}"
    install -Dm644 "${srcdir}/${name}.desktop" "${pkgdir}/usr/share/applications/${name}.desktop"
    install -Dm644 "${srcdir}/${name}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${name}.svg"
}
