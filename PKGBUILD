# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: éclairevoyant
# Contributor: Daniel Mario <github.com/limadm>
# Contributor: Fredrick Brennan <copypaste at kittens dot ph>

pkgname=bdf2psf
pkgver=1.250
pkgrel=1
epoch=1
pkgdesc='Debian utility to convert BDF font files to PSF format'
arch=('any')
url="https://packages.debian.org/unstable/${pkgname}"
depends=(perl)
license=(GPL-2.0-or-later)
source=("https://deb.debian.org/debian/pool/main/c/console-setup/${pkgname}_${pkgver}_all.deb")
sha256sums=('6b833798a039c30490beeb1f545ae475bce9a94f89df4d02f3252deb3b207687')

package() {
  tar -xvf data.tar.xz -C "${pkgdir}"
}
