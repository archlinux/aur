# Maintainer: tak0dan
# Split package: UNI (the engine) is built first, Sunshine Store (its graphical front end) on top.
pkgbase=sunshine-store
pkgname=('uni-pkg' 'sunshine-store')
pkgver=0.7.0
pkgrel=1
# The UNI release this version of the store is built on. A split package has one version, so
# uni-pkg carries the store's version number and contains this UNI release.
_univer=0.4.0
arch=('any')
url="https://github.com/tak0dan/sunshine-store"
license=('GPL-3.0-or-later')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("sunshine-store-$pkgver.tar.gz::https://codeload.github.com/tak0dan/sunshine-store/tar.gz/refs/tags/v$pkgver"
        "uni-$_univer.tar.gz::https://codeload.github.com/tak0dan/UNI-pkg-manager/tar.gz/refs/tags/v$_univer")
sha256sums=('119df1630c21f530599528896822e78f5f949025fbf983795674770b088e084b'
            '25c6004f54e05853ca57d0fc0b7486f9ad1bd04f49c77fd8f25b340987de059c')

build() {
  cd "UNI-pkg-manager-$_univer"
  python -m build --wheel --no-isolation
}

package_uni-pkg() {
  pkgdesc="UNI: one engine for native package managers and extra sources, with a catalogue, add-ons, widgets and a terminal store"
  url="https://github.com/tak0dan/UNI-pkg-manager"
  depends=('python' 'python-rapidfuzz' 'python-textual' 'python-rich' 'polkit' 'libarchive' 'pacman')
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
              'qt6-tools: switch Plasma widgets (qdbus6)'
              'windfall: weather widgets over the desktop')
  cd "UNI-pkg-manager-$_univer"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 uni/engine/helper.py "$pkgdir/usr/lib/uni/sunstore-helper"
  install -Dm644 packaging/io.github.tak0dan.uni.packages.policy \
    "$pkgdir/usr/share/polkit-1/actions/io.github.tak0dan.uni.packages.policy"
  install -Dm644 packaging/uni-catalog.service "$pkgdir/usr/lib/systemd/user/uni-catalog.service"
  install -Dm644 packaging/uni-catalog.timer "$pkgdir/usr/lib/systemd/user/uni-catalog.timer"
  ln -sf uni "$pkgdir/usr/bin/sunstore"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/uni-pkg/LICENSE"
}

package_sunshine-store() {
  pkgdesc="Graphical app store on top of UNI: pacman, AUR, Flatpak, AppImage and Snap, with layouts, themes, add-ons and widgets"
  depends=("uni-pkg=$pkgver-$pkgrel" 'python-pyqt6')
  optdepends=('libjxl: icons of repository apps'
              'qt6-imageformats: extra image formats'
              'inter-font: interface font'
              'ttf-cormorant: heading font')
  cd "sunshine-store-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
}
