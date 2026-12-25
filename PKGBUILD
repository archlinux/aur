# Maintainer: hyperpuncher
pkgname=leantube-bin
pkgver=0.20.0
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
sha256sums_x86_64=('7104fdf8812a53b52c5d46f74ef52d1aca2ae95acd907e8ab339bea58469c34c')
sha256sums_aarch64=('0d3d654d6f271fc61ba02deea79b7bbcae973d3c780cc17d2740f5d5a768c7a1')

package() {
	cd "$srcdir" || return 1
	sh packaging/linux/install.sh "$pkgdir" "$pkgname"
}
