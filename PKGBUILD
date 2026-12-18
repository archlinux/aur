# Maintainer: tak0dan <200241398+tak0dan@users.noreply.github.com>
# Development version of Sunshine Store (the window and terminal front end of UNI), built from the git repository.
pkgname=sunshine-store-git
_pkgname=sunshine-store
pkgver=0.12.18.r0.gb35c681
pkgrel=1
pkgdesc="App store on top of UNI, as a window and in the terminal: pacman, AUR, Flatpak, AppImage and Snap, with themes, add-ons and widgets (git version)"
arch=('any')
url="https://github.com/tak0dan/sunshine-store"
license=('GPL-3.0-or-later' 'LicenseRef-SunshineOS-Images')   # the images are not under the GPL
depends=('uni-pkg-git>=0.8.9' 'python-pyqt6' 'python-textual' 'python-rich')
makedepends=('git')
optdepends=('libjxl: icons of repository apps'
            'qt6-imageformats: extra image formats'
            'inter-font: interface font'
            'ttf-cormorant: heading font')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
install=sunshine-store.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --match 'v*' 2>/dev/null | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' || printf '0.12.9.r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$_pkgname"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  chmod -R u=rwX,go=rX "$pkgdir"
}
