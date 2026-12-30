# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-prop-git
pkgver=1.3.1
pkgrel=1
pkgdesc="HF propagation from your station, on a map, up to 50 MHz. By Costantino Cerrotta IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-PROP"
license=('GPL3')
provides=('ya-prop')
conflicts=('ya-prop')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-PROP/releases/download/v${pkgver}/ya-prop-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('03286da92dc9a052a0a9a01d49a0097d9916b3c323bf39d25c3af6e8fe44e007')
source_aarch64=("https://github.com/ic8tem/YA-PROP/releases/download/v${pkgver}/ya-prop-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('7efae0eb784974ff20457bffab073f533f6b731038c18d958bd5e4c8d842c949')
noextract=("ya-prop-${pkgver}-1-x86_64.pkg.tar.zst" "ya-prop-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-prop-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-PROP/data"
}
