# Maintainer: David Población Criado <davidpblcrd@protonmail.com>
# The publish workflow updates pkgver, pkgrel and the checksums in the AUR on
# every release. The values here are not updated automatically.
pkgname=nasa-wallpaper
pkgver=2.1.4
pkgrel=1
pkgdesc="Change your desktop background with a NASA image. You can set an image from the APOD (Astronomical Picture of the Day) or the NASA Image Library"
arch=("i686" "x86_64" "aarch64" "arm")
url="https://github.com/davidpob99/nasa-wallpaper"
license=("Apache-2.0")
depends=("glibc")
source_i686=("$pkgname-$pkgver-i686.tar.gz::$url/releases/download/v$pkgver/nasa-wallpaper-Linux-i686-gnu.tar.gz")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/nasa-wallpaper-Linux-x86_64-gnu.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/nasa-wallpaper-Linux-aarch64-gnu.tar.gz")
source_arm=("$pkgname-$pkgver-arm.tar.gz::$url/releases/download/v$pkgver/nasa-wallpaper-Linux-arm-gnu.tar.gz")
sha256sums_i686=('02a7e6af0fd12462fb5e65cc35d7680a91e674d680f784199d846c5d89ec1699')
sha256sums_x86_64=('b0c055b01c46756cc9cce951c297198027ffca49fb68a7586ea5614bb7c7085c')
sha256sums_aarch64=('dd002825fefd0f3472487544c3b3c44d416bb6381aaae5db0c237f8748f04861')
sha256sums_arm=('b798fdf7d9baeef6896ba61f7c254bc9087c0fb800750d4eee218dc22fea9654')

package() {
	install -Dm755 "$srcdir/nasa-wallpaper" "$pkgdir/usr/bin/nasa-wallpaper"
}
