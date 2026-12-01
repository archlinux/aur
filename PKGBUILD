# Maintainer: Jenrikku (JkKU)
pkgname=autumn-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="A WIP 3D Land stage editor."
arch=('x86_64' 'aarch64')
url="https://github.com/Jenrikku/Autumn"
license=('GPL-3.0-only')
depends=('dotnet-runtime>=10.0' 'hicolor-icon-theme' 'glfw')
makedepends=('git' 'unzip')
provides=('autumn')
conflicts=('autumn')
source=("autumn.desktop"
        "autumn.svg")
source_x86_64=("Autumn-v$pkgver-x86_64.zip::$url/releases/download/v$pkgver/Autumn-v$pkgver-linux-x64.zip")
source_aarch64=("Autumn-v$pkgver-aarch64.zip::$url/releases/download/v$pkgver/Autumn-v$pkgver-linux-arm64.zip")
sha256sums=('b4aab3c4c51b1b4940ca8dcdc7eadca0a85be47f538a6b0bf1edf4486808bf25'
            '20e9908698469cdd00e397fe4b0858f854f6611589b5f935f6dc208b59530e98')
sha256sums_x86_64=('d3d6c20aae25ca8011fabb9b925228cb1acbe70ef5dc962b4f955d28d42bc9cf')
sha256sums_aarch64=('f9beda6348c432152397f82d01aa41920aa18cdf43711341e0e7c2c3b5baeeba')
options=(!strip !debug)
noextract=("Autumn-v$pkgver.zip")

package() {
	install -d "$pkgdir/usr/share/autumn/"
	install -d "$pkgdir/usr/bin/"

	unzip Autumn-v$pkgver-$CARCH.zip -d "$pkgdir/usr/share/autumn/"

	install -D autumn.desktop "$pkgdir/usr/share/applications/autumn.desktop"
	install -D autumn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/autumn.svg"

	ln -s "/usr/share/autumn/Autumn" "$pkgdir/usr/bin/autumn"
}
