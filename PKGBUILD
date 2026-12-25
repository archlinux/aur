# Maintainer: Macro-Proto
pkgname='desksaw'
pkgver=0.4.0
pkgrel=4
_filename='deskSaw040LINUX'
epoch=
pkgdesc="An interactive Desktop Pet from Casualties:Unknown"
arch=('x86_64')
url="https://github.com/dee-dee-catorce/desksaw"
license=(MIT)
groups=()
depends=()
makedepends=()
checkdepends=()
optdepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
changelog=
source=("$url/releases/download/$pkgver/deskSaw_v040_Linux.zip" "$pkgname.desktop" "newlogo.png")
noextract=()
sha256sums=('3494952383f5f1798b3b263a6139f0d805922758117c8c2f83365c42e9671dcd' 'SKIP' 'SKIP')
validpgpkeys=()


package() {
    mkdir -p "$pkgdir/usr/share/$pkgname"
    cp -r ./linux/* "$pkgdir/usr/share/$pkgname"
    chmod +x "$pkgdir/usr/share/$pkgname/$_filename.$CARCH"
    install -Dm644 "newlogo.png" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.png"
    install -Dm644 "$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
    mkdir -p "$pkgdir/usr/bin/" && ln -s "/usr/share/$pkgname/$_filename.$CARCH" "$pkgdir/usr/bin/$pkgname"
}
