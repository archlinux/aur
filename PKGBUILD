pkgname=classicube-bin
_pkgname=ClassiCube-bin
pkgver=1.4.0
pkgrel=1
scriptver=1.0.2
pkgdesc="Play ClassiCube, our sandbox block game inspired by other similar sandbox block games, today for free! Just click one of the buttons below to start playing!"
arch=('i686' 'x86_64' 'armv7l' 'aarch64')
url="https://www.classicube.net"
conflicts=('classicube' 'classicube-git')
license=('GPL')
depends=('sdl2' 'curl' 'openal' 'zenity' 'yad')
makedepends=('unzip')
sha256sums_i686=('835c96b7a8dcf09f48d81364d307eb12162913a8a9c0a18be64934ca6b2e092d'
                 '615820fbdd192dc75dc3982e632b29447d37cdad83f83047f1f7b99a4a679dd4')
sha256sums_x86_64=('2c372199c838893bf3543aef7023becf9a1b1bc8be5f201f9dedcbde2d0f36f1'
                   '615820fbdd192dc75dc3982e632b29447d37cdad83f83047f1f7b99a4a679dd4')
sha256sums_armv7l=('4ede0dcfa62fa43a82166709cc99ff1cd49339a61d36ccb82a83c52ed4111e08'
                   '615820fbdd192dc75dc3982e632b29447d37cdad83f83047f1f7b99a4a679dd4')
sha256sums_aarch64=('356a3b2e9efdadd6ab5f6333f8cd89258e976e9827ac25d21e3d99057f426e57'
                    '615820fbdd192dc75dc3982e632b29447d37cdad83f83047f1f7b99a4a679dd4')
source_i686=(
"ClassiCube-i686.tar.gz::https://gitlab.com/linuxbombay/classicube/binaries/$pkgver/-/raw/main/ClassiCube-i686.tar.gz" 
"https://gitlab.com/linuxbombay/classicube/classicube/-/archive/$scriptver/classicube-$scriptver.tar.bz2")
source_x86_64=(
"ClassiCube-x64.tar.gz::https://gitlab.com/linuxbombay/classicube/binaries/$pkgver/-/raw/main/ClassiCube-x64.tar.gz" 
"https://gitlab.com/linuxbombay/classicube/classicube/-/archive/$scriptver/classicube-$scriptver.tar.bz2")
source_armv7l=(
"ClassiCube-arm7l.tar.gz::https://gitlab.com/linuxbombay/classicube/binaries/$pkgver/-/raw/main/ClassiCube-arm7l.tar.gz" 
"https://gitlab.com/linuxbombay/classicube/classicube/-/archive/$scriptver/classicube-$scriptver.tar.bz2")
source_aarch64=(
"ClassiCube-arm64.tar.gz::https://gitlab.com/linuxbombay/classicube/binaries/$pkgver/-/raw/main/ClassiCube-arm64.tar.gz"
"https://gitlab.com/linuxbombay/classicube/classicube/-/archive/$scriptver/classicube-$scriptver.tar.bz2")

package() {
	install -dm755 "$pkgdir/usr/share/games/ClassiCube"
	install -dm755 "$pkgdir/usr/share/pixmaps"
	install -dm755 "$pkgdir/usr/bin"
        cd $srcdir
        rm -rf "$srcdir/ClassiCube/install-desktop-entry.sh"
        cp -r ClassiCube "$pkgdir/usr/share/games/"
	cd $srcdir/classicube-$scriptver
	cp -r ./ "$pkgdir/usr/share/games/ClassiCube"
	cp -r "$pkgdir/usr/share/games/ClassiCube/classicube.svg" "$pkgdir/usr/share/pixmaps"

    # Link to binary
    ln -s "/usr/share/games/ClassiCube/classicube.sh" "$pkgdir/usr/bin/classicube"

    # Desktop Entry
    install -Dm644 "$srcdir/classicube-$scriptver/ClassiCube.desktop" \
        "$pkgdir/usr/share/applications/ClassiCube.desktop"
    sed -i s%/usr/share%/opt% "$pkgdir/usr/share/applications/ClassiCube.desktop"
}
