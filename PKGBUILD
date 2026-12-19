# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=svn2cl
pkgver=0.14
pkgrel=1
pkgdesc="Generate a GNU-style ChangeLog from a Subversion repository log"
arch=('any')
url="https://arthurdejong.org/svn2cl/"
license=('BSD-3-Clause')
depends=('libxslt' 'sh' 'subversion')
source=("https://arthurdejong.org/svn2cl/${pkgname}-${pkgver}.tar.gz")
sha256sums=('a1beb1ee03c7247c2f89792ac5bf91cb4e5ee9bdee839e2208ec9f3aacd738f2')

package() {
  cd "${pkgname}-${pkgver}"
  # The script looks for its stylesheets next to itself and follows symlinks.
  install -Dm755 svn2cl.sh "${pkgdir}/usr/share/${pkgname}/svn2cl.sh"
  install -m644 svn2cl.xsl svn2html.xsl svn2html.css authors.xml "${pkgdir}/usr/share/${pkgname}/"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/share/${pkgname}/svn2cl.sh" "${pkgdir}/usr/bin/svn2cl"
  install -Dm644 svn2cl.1 "${pkgdir}/usr/share/man/man1/svn2cl.1"
  install -Dm644 README NEWS ChangeLog -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  sed -n '/Copyright (C)/,/^INTRODUCTION/{/^INTRODUCTION/d;p}' README > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
