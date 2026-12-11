# Maintainer: Marcus Spencer <marcus at marcusspencer dot us>

_pkgbase=b43-next
pkgname="${_pkgbase}-dkms-git"
pkgver=r747.9805893
pkgrel=1
pkgdesc='Drop-in replacement for the b43 driver with improved hardware support'
arch=('any')
url='https://github.com/aleferri/b43-next'
license=('GPL-2.0-only')
depends=('dkms' 'b43-firmware')
makedepends=('git')
conflicts=("${_pkgbase}")
source=("${pkgname}::git+${url}.git"
        'dkms.conf')
b2sums=('SKIP'
        'b6b27c07e4a0033ce52f19e8ae30b6529a1b13f5ea8ed927db182b1a6e6e8a3d716cb18fcb52e43daa58e0f7b41e0077c01f062f519952129f290552e691977f')

pkgver() {
  cd "${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  # Copy dkms.conf
  install -Dm644 dkms.conf "${pkgdir}/usr/src/${_pkgbase}-${pkgver}/dkms.conf"

  cd "${pkgname}"

  # Copy sources (including Makefile)
  cp --update=none -r * "${pkgdir}/usr/src/${_pkgbase}-${pkgver}/"

  # Set name and version
  sed -e "s/@_PKGBASE@/${_pkgbase}/" \
      -e "s/@PKGVER@/${pkgver}/" \
      -i "${pkgdir}/usr/src/${_pkgbase}-${pkgver}/dkms.conf"

  # Blacklists the conflicting b43 module and adds udev rules
  DESTDIR="${pkgdir}" make install-config
}
