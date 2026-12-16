# Maintainer: Brandon Pollack <brandonpollack23@gmail.com>
pkgname=hyprfocus-hyprland-0.57.2-and-up
pkgver=2.1.0
pkgrel=1
pkgdesc="Focus animations (flash, shrink) for Hyprland, pyt0xic's hyprfocus ported to Hyprland 0.57.2 and up"
arch=('x86_64')
url="https://github.com/brandonpollack23/hyprfocus"
license=('BSD-3-Clause')
# Builds on 0.56 too. The plugin only loads into the exact Hyprland build it was
# compiled against, so rebuild it after every Hyprland update.
depends=('hyprland>=0.56.0' 'gcc-libs' 'glibc')
install=hyprfocus.install
source=("hyprfocus-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b1c4a8d5c9eb46f781de8aba5b46a642bf199c1ec508a8cbac7ba0c9bbd618e6')

build() {
    cd "hyprfocus-${pkgver}"
    make all
}

package() {
    cd "hyprfocus-${pkgver}"
    install -Dm755 hyprfocus.so "${pkgdir}/usr/lib/hyprfocus.so"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
