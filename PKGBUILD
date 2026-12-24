# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=display-dhammapada
pkgver=2.5
pkgrel=1
pkgdesc="Augments fortune-dhammapada adding additional options, translation notes, and optional Zenity GUI"
arch=('any')
license=('GPL-3.0-or-later')
url="https://gitlab.com"
depends=('fortune-mod-dhammapada' 'bash' 'gawk' 'zenity')
source=("dhammapada.about" "dhammapada.m.about" "dhammapada.de.about" "dhammapada.pl.about" "display-dhammapada" "display-dhammapada.1.gz" "display-dhammapada.desktop" "display-dhammapada.svg")

package() {
    install -d "${pkgdir}/usr/share/display-dhammapada/"
    install -d "${pkgdir}/usr/bin/"
    install -d "${pkgdir}/usr/share/man/man1/"
    install -d "${pkgdir}/usr/share/applications/"
    install -d "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

    install -m 644 "${srcdir}/dhammapada.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.about"
    install -m 644 "${srcdir}/dhammapada.m.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.m.about"
    install -m 644 "${srcdir}/dhammapada.de.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.de.about"
    install -m 644 "${srcdir}/dhammapada.pl.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.pl.about"
    install -m 755 "${srcdir}/display-dhammapada" "${pkgdir}/usr/bin/display-dhammapada"
    install -m 644 "${srcdir}/display-dhammapada.1.gz" "${pkgdir}/usr/share/man/man1/display-dhammapada.1.gz"
    install -m 644 "${srcdir}/display-dhammapada.desktop" "${pkgdir}/usr/share/applications/display-dhammapada.desktop"
    install -m 644 "${srcdir}/display-dhammapada.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/display-dhammapada.svg"
}
sha256sums=('55aed3bd5a0a80ecff5a6e5a65b5e9d579bbf600706856e83895b02fba539a7f'
            '2a67fe3c801483f5885342f34ed843fd7dd11100285a8eb38015187eab4e5245'
            'cd6dd5f178eab774f7caf55f72747ca6cf9d0be98c74f725acc883f687a31a8f'
            '0aec40c21d9be7c384f8250e371b39b025a00dde62d8a7b3b5fce5f35156112c'
            'a3382aa91a270e8f7fae6ecfc957c0501c8035a9b732ff2ea7dbb1bd6ae0732b'
            'c8d6cdb5001e4f3127931aca16e65e7efa1e4b834d725b31f5dd2d1434901b49'
            'e16c1fb0e7579264aa25b733b23e9c2108b535696aa67f6d60c856b4f0ba6a77'
            '65ab1a9995ae9e1b21631872f7920d62c831ce4e0c213e7d85ca72c86098e2c9')
