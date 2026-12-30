# Maintainer: hyperpuncher
pkgname=thorn-bin
pkgver=0.3.17
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=${pkgver}")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/thorn-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('ee119c1e33a457f78c67d88e27e88cc2e0791bf9e9f9fd18119ec7fe60f94c70')

package() {
	install -Dm755 "${srcdir}/thorn-${pkgver}-linux-x64/thorn" "${pkgdir}/usr/bin/thorn"
	install -Dm644 "${srcdir}/thorn-${pkgver}-linux-x64/THIRD_PARTY.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY.md"
}
