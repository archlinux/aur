# Maintainer: TheFeelTrain <the@feeltra.in>
# Contributor: Josh Holmer <jholmer.in@gmail.com>

_plug=zsmooth
pkgname=vapoursynth-plugin-${_plug}
pkgver=0.20.2
pkgrel=1
pkgdesc="Plugin for VapourSynth: ${_plug}"
arch=('x86_64')
url='https://github.com/adworacz/zsmooth'
license=('MIT')
depends=('vapoursynth')
makedepends=('zig0.16')
source=("https://github.com/adworacz/zsmooth/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('1e015175fefeac09f9aa6bc65d9ea364b37aa31c7d931fcc372c964a12acf4ed')

build() {
	cd "zsmooth-${pkgver}"
	zig-0.16 build -Doptimize=ReleaseFast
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
