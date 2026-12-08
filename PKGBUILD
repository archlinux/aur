# Maintainer: hyperpuncher
pkgname=leantube-bin
pkgver=0.12.0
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
sha256sums_x86_64=('4a4b7bc6fd4f1bda1ffd0771a8f737b79e26d8a7dd9562a2c81fc708497e2a0a')
sha256sums_aarch64=('f2a58910aab2cce7d34b8b38e41452946b077d57f45adddba64c700e9e118ac4')

package() {
	cd "$srcdir" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
