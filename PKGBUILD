# Maintainer: bakatrouble <bakatrouble@gmail.com>
pkgname=bakajiten-bin
_pkgname=bakajiten
pkgver=0.5.0
pkgrel=1
pkgdesc='Japanese dictionary with handwriting recognition (prebuilt release)'
arch=('x86_64' 'aarch64')
url="https://github.com/bakatrouble/$_pkgname"
license=('MIT')
depends=('wayland' 'libxkbcommon' 'libx11' 'vulkan-icd-loader' 'hicolor-icon-theme')
provides=("$_pkgname")
conflicts=("$_pkgname" "$_pkgname-git")
options=('!strip' '!debug')
_tag="desktop-v$pkgver"
_raw="$url/raw/$_tag/frontends/iced/packaging/archlinux"
source=("$_pkgname.desktop::$_raw/$_pkgname.desktop"
        "$_pkgname.svg::$_raw/$_pkgname.svg"
        "LICENSE-$pkgver::$url/raw/$_tag/LICENSE")
source_x86_64=("$_pkgname-$pkgver-x86_64::$url/releases/download/$_tag/$_pkgname-linux-x86_64")
source_aarch64=("$_pkgname-$pkgver-aarch64::$url/releases/download/$_tag/$_pkgname-linux-aarch64")
sha256sums=('9b72ae1ccfbd0ee3b648eeb074c3a446e11ad22619d7fbe75d1ecd331225d87d'
            '9cb0b503253c7c9a2e98eb956d1944e01cd4c7ff5d52993b7b7d80b09e0b0d43'
            'c738cc1a44872c968216a9aeda334499e0b6a51b4b63f05bdb143eee0141bc17')
sha256sums_x86_64=('a27e81f987c364eff051376b3f7cb6385a3eeacb8c57453c498218b11cd015f6')
sha256sums_aarch64=('847d12d1f087169f918e8d605f7118b53f789566c63022ff7c2aa56474a89771')

package() {
  install -Dm755 "$srcdir/$_pkgname-$pkgver-$CARCH" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  install -Dm644 "$srcdir/$_pkgname.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgname.svg"
  install -Dm644 "$srcdir/LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
