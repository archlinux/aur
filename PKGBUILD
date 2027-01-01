# Maintainer: willow <willow@purring.fyi>

_pkgname=dmc
pkgname=ferrojack-dmc
pkgver=0.9.46
pkgrel=1
pkgdesc='NES/Famicom-style delta sample encoding and decoding'
# MMX is required.
arch=('i686' 'pentium4' 'x86_64')
url='https://ferrojack.com/more.html'
license=('LicenseRef-custom')
depends=('hicolor-icon-theme' 'sh' 'wine')
makedepends=('icoutils' 'imagemagick')
source=("$_pkgname-$pkgver.zip::https://ferrojack.com/files/dmc.zip"
        'dmc'
        'dmc.desktop')
b2sums=('54af69efbc759295685dab0baef227244c39ccea20731c0b8c48ed0e7b2b22fee949df52e088003677d44180f68656636510ef0808a998298354aa7bbc22532a'
        '721ffcfaf352dab264e96ecef4afd66b8530eb5197197a4fc927cb7614039687eeaf09ee1f30a67366a9cf16ac5399d2f0c980354fc376be7dc529594954c7e4'
        '31a5748e585f4253ee2d7ee4aec431e148f4fb3ed2eed1eb3a796d5d226517e2869795ab2f7a37f66563525381a8fe88adab7358f3e283f1bf8af99b171078d8')

prepare() {
    wrestool -x -t 14 DMC.exe > "$_pkgname.ico"
    magick "$_pkgname.ico" "$_pkgname.png"
}

package() {
    install -Dm644 DMC.exe -t "$pkgdir/usr/share/$_pkgname"
    install -Dm644 readme.txt -t "$pkgdir/usr/share/doc/$_pkgname"
    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin"
    install -Dm644 "$_pkgname-0.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/$_pkgname.png"
    install -Dm644 "$_pkgname-1.png" "$pkgdir/usr/share/icons/hicolor/16x16/apps/$_pkgname.png"
    install -Dm644 "$_pkgname.desktop" -t "$pkgdir/usr/share/applications"
}
