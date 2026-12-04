# Maintainer: Violeta Veras <vverasagreda at gmail dot com>
# Contributor: Alexey Peschany <archlinux at sandboiii dot xyz>
# Contributor: Batuhan Baserdem <lastname dot firstname at gmail dot com>
# Contributor: Dave Kleinschmidt <dave.f.kleinschmidt at gmail dot com>

pkgname=spaceship-prompt
pkgver=4.22.7
pkgrel=2
pkgdesc="A Zsh prompt for Astronauts"
arch=('any')
url="https://spaceship-prompt.sh/"
license=('MIT')
depends=('zsh')
provides=('spaceship-zsh-theme')
install="${pkgname}.install"
source=("$pkgname-$pkgver.tar.gz::https://github.com/${pkgname}/${pkgname}/archive/v${pkgver}.tar.gz"
        "$pkgname.install")
sha256sums=('e95d059da22c0bcf0f9543acb0077c361b70d43aceba0df5773681523461de87'
            '31528583248ee4bb49866b2aebbe966e002290cdf011a35446538190c937331d')

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    local _dest="${pkgdir}/usr/lib/${pkgname}"

    install -Dm644 spaceship.zsh "${_dest}/spaceship.zsh"
    install -Dm644 async.zsh     "${_dest}/async.zsh"
    find lib sections -type f -exec install -Dm644 {} "${_dest}/{}" \;

    ln -s spaceship.zsh "${_dest}/spaceship.zsh-theme"

    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md  "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
