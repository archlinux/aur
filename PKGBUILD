# Maintainer: Gerard Ribugent <ribugent <at> gmail <dot> com>

pkgname=dreamm
pkgver=4.0
pkgrel=1
pkgdesc='Bespoke emulator for LucasArts, Lucasfilm, and Lucas Learning games'
arch=('x86_64' 'aarch64')
url='https://dreamm.aarongiles.com/'
license=('custom:proprietary')
depends=('alsa-lib' 'curl' 'sdl2' 'util-linux-libs')
optdepends=('xdg-utils: open web links and folders from the UI')
options=('!strip')
source=('dreamm.desktop')
source_x86_64=("${url}releases/${pkgname}-${pkgver}-linux-x64.tgz")
source_aarch64=("${url}releases/${pkgname}-${pkgver}-linux-arm64.tgz")
sha256sums=('a9bbf7b12754e8e05989af7a973afe70d6ee6267de43f1afe630280232568c73')
sha256sums_x86_64=('fecb5daf6c6d438fa72a46180ee81a1d55c79973db18142e684ba197096b8044')
sha256sums_aarch64=('a22761289bcd4bb1c49f9de5b374836facbeb76b31d721c57a707f05bfbc6ae4')

package() {
	install -Dm0755 "$srcdir/dreamm" "$pkgdir/usr/bin/dreamm"
	install -Dm0644 "$srcdir/dreamm.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/dreamm.png"
	install -Dm0644 "$srcdir/dreamm.desktop" "$pkgdir/usr/share/applications/dreamm.desktop"
	install -Dm0644 "$srcdir/readme.txt" "$pkgdir/usr/share/doc/$pkgname/readme.txt"
}
