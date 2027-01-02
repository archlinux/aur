# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=meo-kde-460fbe612ac0bb760e3467e4e147039b398e524e
pkgname=meo-icon-studio-beta
pkgver=0.1.0
pkgrel=8
pkgdesc="MeoArch per-application icon renderer and reviewed identity source sheet (Beta channel)"
arch=('any')
conflicts=('meo-icon-studio')
provides=('meo-icon-studio=0.1.0')
url='https://github.com/QwQdoge/meo-kde'
license=('GPL-3.0-or-later')
depends=('meo-icons>=0.4.0' 'hicolor-icon-theme' 'python-pillow' 'pyside6' 'qt6-svg')
# A pre-package Studio was installed by a bounded developer bootstrap on a
# small number of systems. The matching install hook adopts only that exact
# legacy path through pacman's .pacnew flow; remove both after this one-cycle
# migration has reached supported upgrades.
backup=('usr/bin/meo-app-icon-studio')
install=meo-icon-studio.install
source=('meo-kde-460fbe612ac0bb760e3467e4e147039b398e524e.tar.gz::https://codeload.github.com/QwQdoge/meo-kde/tar.gz/460fbe612ac0bb760e3467e4e147039b398e524e')
sha256sums=('e8cbb7d37f187c529b1f014ceb6486ed3c4ee2d21ec11d1a3a5df17a2fe98471')

package() {
  install -Dm755 "$srcdir/$_srcdir/tools/icons/app_icon_studio.py" \
    "$pkgdir/usr/bin/meo-app-icon-studio"
  install -d "$pkgdir/usr/share/meo-icon-studio/application-identities"
  cp -a "$srcdir/$_srcdir/assets/icons/application-identities/." \
    "$pkgdir/usr/share/meo-icon-studio/application-identities/"
  install -Dm644 "$srcdir/$_srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
