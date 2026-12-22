# Maintainer: hyperpuncher
pkgname=thorn-bin
pkgver=0.3.9
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=${pkgver}")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/thorn-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('5ceeaced8a63bdb1a9b1993837beda331dd2a936660371c3a00e46ac7a8d21ee')

package() {
	install -Dm755 "${srcdir}/thorn-${pkgver}-linux-x64/thorn" "${pkgdir}/usr/bin/thorn"
	install -Dm644 "${srcdir}/thorn-${pkgver}-linux-x64/THIRD_PARTY.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY.md"
}
