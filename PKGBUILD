# Maintainer: hyperpuncher
pkgname=thorn-bin
pkgver=0.3.6
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=${pkgver}")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/thorn-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('24dabf4925c554151ef566b433a662e48e1b840de927bee7ed2a0d40d0632716')

package() {
	install -Dm755 "${srcdir}/thorn-${pkgver}-linux-x64/thorn" "${pkgdir}/usr/bin/thorn"
	install -Dm644 "${srcdir}/thorn-${pkgver}-linux-x64/THIRD_PARTY.md" \
		"${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY.md"
}
