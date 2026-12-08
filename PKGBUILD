# Maintainer: hyperpuncher
pkgname=leantube-bin
pkgver=0.13.0
pkgrel=1
pkgdesc='lightweight native YouTube client for TV and desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/hyperpuncher/leantube'
license=('MIT AND Zlib AND ISC AND OFL-1.1')
depends=('curl' 'glibc' 'hicolor-icon-theme' 'mpv' 'sdl3' 'sdl3_image'
	'sdl3_ttf' 'zlib')
provides=("leantube=$pkgver")
conflicts=('leantube')
options=('!strip' '!debug')
source_x86_64=("$pkgname-$pkgver-linux-x64.tar.zst::$url/releases/download/v$pkgver/leantube-linux-x64.tar.zst")
source_aarch64=("$pkgname-$pkgver-linux-arm64.tar.zst::$url/releases/download/v$pkgver/leantube-linux-arm64.tar.zst")
sha256sums_x86_64=('fb9867b3725050f1f5a16e6db2ba77447fa6298a25b2cf8c59bc9b4feea07c49')
sha256sums_aarch64=('7a45908c27c6d8d40384cd02f15fcd68f989c58897bf089c0f15e999cb7bf2bc')

package() {
	cd "$srcdir" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
