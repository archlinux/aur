# Maintainer: MeoArch <https://github.com/QwQdoge>
_srcdir=meo-kde-70c06de301277bce19979dced8921b612710b301
pkgname=meo-icon-studio-beta
pkgver=0.1.0
pkgrel=5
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
source=('meo-kde-70c06de301277bce19979dced8921b612710b301.tar.gz::https://codeload.github.com/QwQdoge/meo-kde/tar.gz/70c06de301277bce19979dced8921b612710b301')
sha256sums=('1fbd94490f5cd134b92ccd04efd6d55cd14715c1e4a08fb3faac1a2ef71f57ab')

package() {
  install -Dm755 "$srcdir/$_srcdir/tools/icons/app_icon_studio.py" \
    "$pkgdir/usr/bin/meo-app-icon-studio"
  install -d "$pkgdir/usr/share/meo-icon-studio/application-identities"
  cp -a "$srcdir/$_srcdir/assets/icons/application-identities/." \
    "$pkgdir/usr/share/meo-icon-studio/application-identities/"
  install -Dm644 "$srcdir/$_srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
