# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-gt-git
pkgver=1.5.0
pkgrel=1
pkgdesc="YA-GT: spotting of a callsign, LoTW, QLog, and UDP decodes on a layered map. By Costantino Cerrotta, IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-GT"
license=('GPL3')
provides=('ya-gt')
conflicts=('ya-gt')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-GT/releases/download/v${pkgver}/ya-gt-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('95416bf9a6df61453099aa93635be0cbc3e5d3aae3b618e3fc33f1cfaee48368')
source_aarch64=("https://github.com/ic8tem/YA-GT/releases/download/v${pkgver}/ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('b9c1a54efc04b6967e29dc3c41ceaafd2462351b39c7fcf17b0f2246c4d00514')
noextract=("ya-gt-${pkgver}-1-x86_64.pkg.tar.zst" "ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-GT/data"
}
