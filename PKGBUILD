# maintainer: verse <versedev.store@proton.me>
pkgname=clak-bin
_pkgname=clak
pkgver=0.10.1
pkgrel=1
pkgdesc="Fast and highly stable Vietnamese input method for Fcitx5 and IBus (precompiled binary)"
arch=('x86_64')
url="https://github.com/versenilvis/ClakIME"
license=('0BSD')
depends=('hicolor-icon-theme' 'libinput' 'systemd-libs')
optdepends=(
    'fcitx5: Fcitx5 input method framework support'
    'ibus: IBus input method framework support'
)
provides=('clak' 'fcitx5-clak')
conflicts=('clak' 'fcitx5-clak')
options=('!debug' '!strip')
install=clak-bin.install
source=("$pkgname-$pkgver.tar.xz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-$CARCH.tar.xz")
sha256sums=('SKIP')

package() {
    cp -dr --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
}
