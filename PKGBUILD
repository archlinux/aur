# Maintainer: Jenrikku (JkKU)
pkgname=autumn-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="A WIP 3D Land stage editor."
arch=('x86_64' 'aarch64')
url="https://github.com/Jenrikku/Autumn"
license=('GPL-3.0-only')
depends=('dotnet-runtime>=10.0' 'hicolor-icon-theme' 'glfw')
makedepends=('dotnet-sdk-10.0' 'git' 'unzip')
provides=('autumn')
conflicts=('autumn')
source=("autumn.desktop"
        "autumn.svg")
source_x86_64=("Autumn-v$pkgver.zip::$url/releases/download/v$pkgver/Autumn-v$pkgver-linux-x64.zip")
source_aarch64=("Autumn-v$pkgver.zip::$url/releases/download/v$pkgver/Autumn-v$pkgver-linux-arm64.zip")
sha256sums=('b4aab3c4c51b1b4940ca8dcdc7eadca0a85be47f538a6b0bf1edf4486808bf25'
            '20e9908698469cdd00e397fe4b0858f854f6611589b5f935f6dc208b59530e98')
sha256sums_x86_64=('a82f750e88a2d8e8c9ce23f04f0bd36e7e21b0c84acc28d6adc627e21bf4d2e3')
sha256sums_aarch64=('5bbd28a0e324a913e547d2eb4115d110da52f03af5bb523b4ff3ad633d059a34')
options=(!strip !debug)
noextract=("Autumn-v$pkgver.zip")

package() {
	install -d "$pkgdir/usr/share/autumn/"
	install -d "$pkgdir/usr/bin/"

	unzip Autumn-v$pkgver.zip -d "$pkgdir/usr/share/autumn/"

	install -D autumn.desktop "$pkgdir/usr/share/applications/autumn.desktop"
	install -D autumn.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/autumn.svg"

	ln -s "/usr/share/autumn/Autumn" "$pkgdir/usr/bin/autumn"
}
