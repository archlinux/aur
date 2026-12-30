# Maintainer: VectorFruit <vectorfruit@outlook.com>
pkgname=huawei-share-kde-plugin
pkgver=1.0.1
pkgrel=1
pkgdesc="Huawei Share Plasma 6 applet and KDE integration"
arch=('any')
url="https://github.com/VectorFruit/huawei-share-kde-plugin"
license=('GPL-3.0-only')
depends=('huawei-share-linux' 'plasma-workspace' 'plasma5support' 'qt6-tools' 'python')
optdepends=('dolphin: file manager context menu integration')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('e63c977a6b974e9a976a94045dcd8340873d1432058adeb5dab32ad083d9cb33')

package() {
  cd "$srcdir/huawei-share-kde-plugin-$pkgver"

  install -d "$pkgdir/usr/share/plasma/plasmoids/io.github.vectorfruit.huaweishare"
  cp -a package/. "$pkgdir/usr/share/plasma/plasmoids/io.github.vectorfruit.huaweishare/"

  install -Dm644 package/contents/icons/huawei-share.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/huawei-share.svg"
  install -Dm644 servicemenu/huawei-share.desktop \
    "$pkgdir/usr/share/kio/servicemenus/huawei-share.desktop"
  install -Dm644 misc/huawei-share.notifyrc \
    "$pkgdir/usr/share/knotifications6/huawei-share.notifyrc"

  install -Dm755 scripts/huawei-share-send "$pkgdir/usr/bin/huawei-share-send"
  install -Dm755 scripts/huawei-share-clipboard-send "$pkgdir/usr/bin/huawei-share-clipboard-send"
  install -Dm755 scripts/huawei-share-interface "$pkgdir/usr/bin/huawei-share-interface"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
