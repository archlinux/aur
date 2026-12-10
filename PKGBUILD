# Maintainer: tak0dan
# Split package: UNI (the engine) is built first, Sunshine Store (its graphical front end) on top.
pkgbase=sunshine-store
pkgname=('uni-pkg' 'sunshine-store')
pkgver=0.12.4
pkgrel=1
# The UNI release this version of the store is built on. A split package has one version, so
# uni-pkg carries the store's version number and contains this UNI release.
_univer=0.8.3
# The oldest engine the store accepts. tools/release-aur.py copies it from src/enginever.py (.SRCINFO has
# to hold a plain value, because AUR helpers read it without building); prepare() refuses a stale copy.
_unimin=0.8.3
arch=('any')
url="https://github.com/tak0dan/sunshine-store"
license=('GPL-3.0-or-later')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("sunshine-store-$pkgver.tar.gz::https://codeload.github.com/tak0dan/sunshine-store/tar.gz/refs/tags/v$pkgver"
        "uni-$_univer.tar.gz::https://codeload.github.com/tak0dan/UNI-pkg-manager/tar.gz/refs/tags/v$_univer")
sha256sums=('e135ec26a3ebb0bb26219b6d4626caa5a2b821e18af0f847722bfafb3c231edc'
            'aca8f0f364fa954bdc1c2285d8252a8eb879f896e215a9713e7da245a92071c2')

prepare() {
  local need
  need=$(sed -n 's/^MINIMUM = "\([0-9][0-9.]*\)".*/\1/p' "sunshine-store-$pkgver/src/enginever.py")
  [ "$need" = "$_unimin" ] || { echo "_unimin=$_unimin, but this store source needs UNI $need" >&2; return 1; }
  [ "$(vercmp "$_univer" "$need")" -ge 0 ] || { echo "the bundled UNI $_univer is older than $need" >&2; return 1; }
}

build() {
  cd "UNI-pkg-manager-$_univer"
  python -m build --wheel --no-isolation
}

package_uni-pkg() {
  install=uni-pkg.install
  pkgdesc="UNI: one engine for native package managers and extra sources, with a command line, a catalogue, add-ons and widgets"
  url="https://github.com/tak0dan/UNI-pkg-manager"
  depends=('python' 'python-rapidfuzz' 'python-rich' 'polkit' 'libarchive' 'pacman')
  conflicts=('uni-pkg-git')
  optdepends=('paru: install AUR packages'
              'yay: install AUR packages (alternative to paru)'
              'flatpak: install Flatpak apps'
              'snapd: install Snap packages'
              'archlinux-appstream-data: app names, icons and categories for repository packages'
              'pacman-contrib: count of pending updates (checkupdates)'
              'wine: run Windows apps and games'
              'umu-launcher: run Windows games with Proton'
              'icoutils: program icons for Windows apps'
              'qt6-tools: switch Plasma widgets (qdbus6)')
  cd "UNI-pkg-manager-$_univer"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 uni/engine/helper.py "$pkgdir/usr/lib/uni/sunstore-helper"
  install -Dm644 packaging/io.github.tak0dan.uni.packages.policy \
    "$pkgdir/usr/share/polkit-1/actions/io.github.tak0dan.uni.packages.policy"
  install -Dm644 packaging/uni-catalog.service "$pkgdir/usr/lib/systemd/user/uni-catalog.service"
  install -Dm644 packaging/uni-catalog.timer "$pkgdir/usr/lib/systemd/user/uni-catalog.timer"
  ln -sf uni "$pkgdir/usr/bin/sunstore"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/uni-pkg/LICENSE"
  chmod -R u=rwX,go=rX "$pkgdir"   # a default ACL on the build folder would leave files only root can read
}

package_sunshine-store() {
  install=sunshine-store.install
  license=('GPL-3.0-or-later' 'LicenseRef-SunshineOS-Images')   # the images are not under the GPL
  pkgdesc="App store on top of UNI, as a window and in the terminal: pacman, AUR, Flatpak, AppImage and Snap, with themes, add-ons and widgets"
  depends=("uni-pkg>=$_unimin" 'python-pyqt6' 'python-textual' 'python-rich')
  optdepends=('libjxl: icons of repository apps'
              'qt6-imageformats: extra image formats'
              'inter-font: interface font'
              'ttf-cormorant: heading font')
  cd "sunshine-store-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  chmod -R u=rwX,go=rX "$pkgdir"
}
