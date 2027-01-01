# Maintainer: willow <willow@purring.fyi>

_pkgname=eos
pkgname=eos-bin
pkgver=1.14
pkgrel=1
pkgdesc='end of starchild: survival fantasy and manic shooting adventure'
arch=('x86_64')
url='https://msx.horse/eos/'
license=('GPL-3.0-or-later AND LicenseRef-custom')
depends=('hicolor-icon-theme' 'sh' 'wine')
makedepends=('icoutils' 'imagemagick')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname-$pkgver.zip::https://msx.horse/eos/eos_v${pkgver//./_}.zip"
        "$_pkgname"
        "$_pkgname.desktop")
b2sums=('ebb0b3ed9c2ea7f73a66b14e0a98bf717ae9dd1cfb040f6e07618ad46bee9951f76c909979a556daf0710b4468a8ebab691d57b58a511a87da1e31e03cfb99ce'
        '7018fa36acb52f50ab15ad683bca959121f35c022c0372ac1de08c493ef72a4ecc15b33bf4b16b48f28c11748633b038757ca4cf417fbb6484ef1e16f15b0f20'
        '58113dafb9c4a5363f2e75dff1fb19127316b73f2357e17192127ef2e04f7a007b6bddce27ed4c456360336e9cfe68f08e762c9709261cfde52dd8661356a648')

prepare() {
    wrestool -x -t 14 "eos_v${pkgver//./_}/eos.exe" > "$_pkgname.ico"
    magick "$_pkgname.ico" "$_pkgname.png"
}

package() {
    mkdir -p "$pkgdir/usr/share"/{,doc,licenses}
    cp -r "eos_v${pkgver//./_}" "$pkgdir/usr/share/$_pkgname"
    rm -r "$pkgdir/usr/share/$_pkgname"/{Cache,Screenshots}
    mv "$pkgdir/usr/share/$_pkgname/Documents" "$pkgdir/usr/share/doc/$_pkgname"
    mv "$pkgdir/usr/share/doc/$_pkgname/Licenses" "$pkgdir/usr/share/licenses/$_pkgname"

    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin"
    install -Dm644 "$_pkgname-0.png" "$pkgdir/usr/share/icons/hicolor/24x24/apps/$_pkgname.png"
    install -Dm644 "$_pkgname-1.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/$_pkgname.png"
    install -Dm644 "$_pkgname-2.png" "$pkgdir/usr/share/icons/hicolor/48x48/apps/$_pkgname.png"
    install -Dm644 "$_pkgname.desktop" -t "$pkgdir/usr/share/applications"
}
