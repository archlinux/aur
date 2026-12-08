# Maintainer: Enmanuel Moreira <enmanuelmoreira@gmail.com>

_pkggit=lima

pkgname=lima-bin
pkgver=2.3.1
pkgrel=2
pkgdesc="Linux virtual machines, typically on macOS, for running containerd."
arch=('x86_64')
url="https://github.com/lima-vm/lima"
license=('MIT')
provides=('lima')
conflicts=('lima')
source=("https://github.com/lima-vm/${_pkggit}/releases/download/v${pkgver}/${_pkggit}-${pkgver}-Linux-x86_64.tar.gz")
sha256sums=('7689effbf7725295236084c620d8f6c53e3a5a8d262f14c92fd2e19459e51f13')

package() {
  cp -r "${srcdir}" "${pkgdir}"/usr
  find $pkgdir -iname "${_pkggit}-${pkgver}*" | xargs -r rm -rf
}
