# Maintainer: Omkar Chandorkar <gotenksIN@aospa.co>

pkgname=realfilter-bin
pkgver=0.3.1
pkgrel=1
# pkgrel of the realfilter package that the release workflow attaches to the release.
_srcrel=1
pkgdesc="PipeWire AEC and noise suppression plugins with LV2, offline CLI and settings window (prebuilt)"
arch=('x86_64')
url="https://github.com/gotenksIN/realfilter"
license=('MIT')
depends=('fftw' 'glibc' 'libgcc' 'libsndfile' 'libpipewire' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'pipewire-audio' 'wayland')
optdepends=('vulkan-icd-loader: GPU drawing for realfilter-gui')
provides=("realfilter=$pkgver")
conflicts=('realfilter')
options=('!strip' '!debug')
_pkg="realfilter-$pkgver-$_srcrel-x86_64.pkg.tar.zst"
source=("$_pkg::https://github.com/gotenksIN/realfilter/releases/download/v$pkgver/$_pkg")
noextract=("$_pkg")
# The release workflow fills in the checksum when it publishes this recipe to the AUR.
sha256sums=('c75021078979f76c47358be79ebaae25022352e132608efb99598b9c4ff92e70')

package() {
	bsdtar -xf "$srcdir/$_pkg" -C "$pkgdir" --exclude .BUILDINFO --exclude .MTREE --exclude .PKGINFO
	mv "$pkgdir/usr/share/licenses/realfilter" "$pkgdir/usr/share/licenses/$pkgname"
}
