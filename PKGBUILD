# Maintainer: willow <willow@purring.fyi>

_pkgname=kei
pkgname=ferrojack-kei
pkgver=0.9.393
pkgrel=2
pkgdesc='Advanced 16-step audio sequencer'
# MMX is required.
arch=('i686' 'pentium4' 'x86_64')
url='https://ferrojack.com/kei.php'
license=('LicenseRef-custom')
depends=('fuse3' 'fuse-overlayfs' 'hicolor-icon-theme' 'sh' 'wine')
makedepends=('icoutils' 'imagemagick')
optdepends=('ferrojack-kei-7packs: sample KITs every week of 2027')
conflicts=('kei')
source=("$_pkgname-$pkgver.zip::https://ferrojack.com/files/kei${pkgver//./}.zip"
        'kei'
        'kei.desktop')
b2sums=('5f359342111ec2c61e23a44b44c33626b8b4d4e75f4e4b498ffff8e07619def6c8c7fd1b31959c079a160417499d75784a61927fc9a2c1eea165b0220179c09b'
        '22e8f840d08f023aad4ae577201d96bf07a233c6e86b3fe1a7e332ee359e6849eec454bbb28c093396fcfc1a90af2855a27d744df0b1d98b5746d1825ab04d92'
        '502159ac30556164f1ee268d6d73329cdb2aa7f6fc49188fde9340ce1c745d1ace78e8078e9d19a2829edb3a660a318462ff317b5eed36999c69cd93e399abd4')

prepare() {
    wrestool -x -t 14 'KEI/KEI.EXE' > "$_pkgname.ico"
    magick "$_pkgname.ico" "$_pkgname.png"
}

package() {
    mkdir -p "$pkgdir/usr/share"/{,doc}
    cp -r 'KEI' "$pkgdir/usr/share/$_pkgname"
    mv "$pkgdir/usr/share/$_pkgname/DOCS" "$pkgdir/usr/share/doc/$_pkgname"

    install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin"
    install -Dm644 "$_pkgname-0.png" "$pkgdir/usr/share/icons/hicolor/32x32/apps/$_pkgname.png"
    install -Dm644 "$_pkgname-1.png" "$pkgdir/usr/share/icons/hicolor/16x16/apps/$_pkgname.png"
    install -Dm644 "$_pkgname.desktop" -t "$pkgdir/usr/share/applications"
}
