# Maintainer: TheFeelTrain <the@feeltra.in>
# Contributor: Josh Holmer <jholmer.in@gmail.com>

_plug=zsmooth
pkgname=vapoursynth-plugin-${_plug}
pkgver=0.20.1
pkgrel=1
pkgdesc="Plugin for VapourSynth: ${_plug}"
arch=('x86_64')
url='https://github.com/adworacz/zsmooth'
license=('MIT')
depends=('vapoursynth')
makedepends=('zig>=0.16' 'zig<0.17')
source=("https://github.com/adworacz/zsmooth/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('7049b85bcce770713034879141fdf29c89832e8c1d90d844789b8c6659197684')

build() {
	cd "zsmooth-${pkgver}"
	zig build -Doptimize=ReleaseFast
}

package() {
	cd "zsmooth-${pkgver}"

	# Determine the dynamic plugin directory of the installed VapourSynth package
	PLUGINDIR=$(python -c "import vapoursynth; print(vapoursynth.get_plugin_dir())")

	# Install the compiled plugin library
	install -Dm755 zig-out/lib/libzsmooth.so "${pkgdir}${PLUGINDIR}/libzsmooth.so"

	# Install documentation & licensing
	install -Dm644 README.md "${pkgdir}/usr/share/doc/vapoursynth/plugins/${_plug}/README.md"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
