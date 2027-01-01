# Maintainer: willow <willow@purring.fyi>

_pkgname=s9x
pkgname=ferrojack-s9x
pkgver=0.9.55
pkgrel=1
pkgdesc='Two-grain time stretching and pitch shifting'
# MMX is required.
arch=('i686' 'pentium4' 'x86_64')
url='https://ferrojack.com/more.html'
license=('LicenseRef-custom')
depends=('hicolor-icon-theme' 'sh' 'wine')
makedepends=('icoutils' 'imagemagick')
source=("$_pkgname-$pkgver.zip::https://ferrojack.com/files/s9x.zip"
        's9x'
        's9x.desktop')
b2sums=('b0ecb1e90542944adb5ff68e7b9acf8f325684c2aefc67d49496cee64716fb3501c887bbe4b21fa1ee9dd9e9e01ebe4aac1d205239c5f6c0c15176da49866287'
        'eb550c6f037fe08699acc0d749a3ad35675050486f63018b7b808187ac6e440a27f5503767354f81652740d9b501b1136ae779fab7bd27fc974cfda0dcf12b13'
        'f32f8f7e5b24cfbb5c61beed7bfceb4e109a4bd61108a6c38424cdef94b607003816b84d1887d0e2a0b16b05c9bfd9670d47d69e5a5395371431b56c930b54dd')

prepare() {
    wrestool -x -t 14 S9X.exe > "$_pkgname.ico"
    magick "$_pkgname.ico" "$_pkgname.png"
}

package() {
    install -Dm644 S9X.exe -t "$pkgdir/usr/share/$_pkgname"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$_pkgname"
    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin"
    install -Dm644 "$_pkgname-0.png" "$pkgdir/usr/share/icons/hicolor/16x16/apps/$_pkgname.png"
    install -Dm644 "$_pkgname-1.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/$_pkgname.png"
    install -Dm644 "$_pkgname.desktop" -t "$pkgdir/usr/share/applications"
}
