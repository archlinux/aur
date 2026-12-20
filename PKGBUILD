# Maintainer: Omkar Chandorkar <gotenksIN@aospa.co>

pkgname=realfilter-bin
pkgver=0.3.2
pkgrel=1
# pkgrel of the realfilter package that the release workflow attaches to the release.
_srcrel=1
pkgdesc="PipeWire AEC and noise suppression plugins with LV2, offline CLI and settings window (prebuilt)"
arch=('x86_64')
url="https://github.com/gotenksIN/realfilter"
license=('MIT')
depends=('fftw' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libsndfile' 'libpipewire' 'libstdc++' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'pipewire-audio' 'wayland')
optdepends=('vulkan-icd-loader: GPU drawing for realfilter-gui')
provides=("realfilter=$pkgver")
conflicts=('realfilter')
options=('!strip' '!debug')
_pkg="realfilter-$pkgver-$_srcrel-x86_64.pkg.tar.zst"
source=("$_pkg::https://github.com/gotenksIN/realfilter/releases/download/v$pkgver/$_pkg")
noextract=("$_pkg")
# The release workflow fills in the checksum when it publishes this recipe to the AUR.
sha256sums=('4114f39369e6b57488ae48ff0696ee326cca0b371f4ff994c0fa5cf40d31c478')

package() {
	bsdtar -xf "$srcdir/$_pkg" -C "$pkgdir" --exclude .BUILDINFO --exclude .MTREE --exclude .PKGINFO
	mv "$pkgdir/usr/share/licenses/realfilter" "$pkgdir/usr/share/licenses/$pkgname"
}
