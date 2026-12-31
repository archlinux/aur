# Maintainer: asm0dey <pavel.finkelshtein@gmail.com>

pkgname=inkline-bin
_pkgname=inkline
pkgver=0.4.0
pkgrel=1
pkgdesc='Native Markdown editor that shows your text formatted as you write'
arch=('x86_64')
url='https://github.com/asm0dey/inkline'
# OFL-1.1 covers the IBM Plex fonts embedded in the binary.
license=('MIT AND OFL-1.1')
# Everything after hicolor-icon-theme is loaded with dlopen, so namcap reports it as unneeded.
depends=('glibc' 'hicolor-icon-theme' 'fontconfig' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland')
optdepends=('xdg-desktop-portal: file dialogs'
    'zenity: file dialogs without a desktop portal')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The release tarball does not include the font licence.
source=("IBMPlexMono-OFL-$pkgver.txt::https://raw.githubusercontent.com/asm0dey/inkline/v$pkgver/assets/IBMPlexMono-OFL.txt")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/inkline-linux-x86_64.tar.gz")
sha256sums=('37784b44044a4ffd9256702b7c0982c37e5c8887ba90c6dca0479aea93dc898d')
sha256sums_x86_64=('beb78ca3fefcdfcbc663e9b81a71383ac9868f32c4bd1181b2774b93d95b2bd9')

package() {
    install -Dm644 "IBMPlexMono-OFL-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/IBMPlexMono-OFL.txt"
    cd "$_pkgname"
    install -Dm755 inkline "$pkgdir/usr/bin/inkline"
    install -Dm644 assets/linux/inkline.desktop "$pkgdir/usr/share/applications/inkline.desktop"
    install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/inkline.svg"
    install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/inkline.png"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
