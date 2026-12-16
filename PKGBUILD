# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=display-dhammapada
pkgver=2.1
pkgrel=2
pkgdesc="display-dhammapada"
arch=('any')
license=('GPLv3')
url="https://gitlab.com/bodhi.zazen/display-dhammapada"
depends=('fortune-mod-dhammapada' 'bash' 'gawk')
source=("dhammapada.about" "dhammapada.m.about" "dhammapada.de.about" "dhammapada.pl.about" "display-dhammapada" "display-dhammapada.1.gz")

package() {
    # Create the destination directory
    install -d "${pkgdir}/usr/share/display-dhammapada/"
    install -d "${pkgdir}/usr/bin/"

    # Copy the source file to the destination
    install -m 644 "${srcdir}/dhammapada.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.about"
    install -m 644 "${srcdir}/dhammapada.m.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.m.about"
    install -m 644 "${srcdir}/dhammapada.de.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.de.about"
    install -m 644 "${srcdir}/dhammapada.pl.about" "${pkgdir}/usr/share/display-dhammapada/dhammapada.pl.about"
    install -Dm755 "${srcdir}/display-dhammapada" "${pkgdir}/usr/bin/display-dhammapada"
    install -Dm644 "${srcdir}/display-dhammapada.1.gz" "${pkgdir}/usr/share/man/man1/display-dhammapada.1.gz"
}

sha256sums=(
            '55aed3bd5a0a80ecff5a6e5a65b5e9d579bbf600706856e83895b02fba539a7f'
            '2a67fe3c801483f5885342f34ed843fd7dd11100285a8eb38015187eab4e5245'
            'cd6dd5f178eab774f7caf55f72747ca6cf9d0be98c74f725acc883f687a31a8f'
            '0aec40c21d9be7c384f8250e371b39b025a00dde62d8a7b3b5fce5f35156112c'
            '72174b14f9fe2037fc1972f788911e617524374ddaf6664f89f9da41c7da0e56'
            '0595214576769921791106f7f803d93647595f85b5b9fce7a404c464ecf04279'
)
