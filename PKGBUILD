# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: Leonidas Arvanitis <l.arvanitis@gmail.com>

_name=pencil
pkgname="${_name}-bin"
pkgver=4.1.0
pkgrel=1
pkgdesc="Sketching and GUI prototyping/wireframing tool"
arch=(x86_64)
url="http://pencil.evolus.vn/"
license=('GPL-2.0-only')
provides=("${_name}")
conflicts=("${_name}")
replaces=(evolus-pencil-bin)
depends=(alsa-lib gtk3 nss)

source=("https://pencil.evolus.vn/dl/V${pkgver}.ga/Pencil_${pkgver}.ga_amd64.deb")
sha256sums=('b33389c299c7bcbc7684e6191a5346699dd19329071d5941c0b71d9b237044f9')

package() {
  bsdtar -xJf data.tar.xz -C "${pkgdir}/"
  install -d "${pkgdir}/usr/bin/"
  ln -s "/opt/Pencil/pencil" "${pkgdir}/usr/bin/pencil"

  rm -r "${pkgdir}/usr/share/doc"
}

