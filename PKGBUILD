# Maintainer: hyperpuncher
pkgname=thorn-bin
pkgver=0.3.3
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=${pkgver}")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/thorn-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('c4cde545f70a96470b6384114849688a0e4abd67749c0eb88fc18a7eaac96140')

package() {
	install -Dm755 "${srcdir}/thorn-${pkgver}-linux-x64/thorn" "${pkgdir}/usr/bin/thorn"
	install -Dm644 "${srcdir}/thorn-${pkgver}-linux-x64/THIRD_PARTY.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY.md"
}
