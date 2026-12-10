# Maintainer: Patrick M. <aur at patrickmang dot de>

_reponame="taiki_cursor"
pkgname=xcursor-taiki-git
pkgver=r13.38b58fa
pkgrel=1
pkgdesc="A free, scalable cursor theme."
arch=('any')
makedepends=('inkscape' 'python3' 'xorg-xcursorgen' 'imagemagick')
url="https://github.com/p-mng/${_reponame}"
license=('MIT', 'CC-BY-SA-4.0')
source=("git+https://github.com/p-mng/${_reponame}.git")
sha512sums=('SKIP')

pkgver() {
  cd "${_reponame}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${_reponame}"

  python3 build.py
}

package() {
  cd "${_reponame}"

  install -Ddm755 "${pkgdir}/usr/share/icons"
  cp -r --no-preserve=ownership "${srcdir}/${_reponame}/dist/taiki_cursor" "${pkgdir}/usr/share/icons/"
  cp -r --no-preserve=ownership "${srcdir}/${_reponame}/dist/taiki_cursor_shadow" "${pkgdir}/usr/share/icons/"
  cp -r --no-preserve=ownership "${srcdir}/${_reponame}/dist/taiki_cursor_black" "${pkgdir}/usr/share/icons/"
  cp -r --no-preserve=ownership "${srcdir}/${_reponame}/dist/taiki_cursor_black_shadow" "${pkgdir}/usr/share/icons/"
  
  install -Dm644 "LICENSE.BY-SA-4.0" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.BY-SA-4.0"
  install -Dm644 "LICENSE.MIT" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.MIT"
}
