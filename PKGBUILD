# Maintainer: hyperpuncher
pkgname=leantube-bin
pkgver=0.23.0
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
sha256sums_x86_64=('1d509569ae36ee7ebeff07a9a7fd43f20edec9219f1b5f1ba473fb3d8870eabc')
sha256sums_aarch64=('f884c5c47405b8269d1c32b60e103d125cc42b33d0dfc60a45e90d98b3ad707d')

package() {
	cd "$srcdir" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
