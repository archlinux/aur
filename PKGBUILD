# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-gt-git
pkgver=1.6.1
pkgrel=1
pkgdesc="YA-GT: spotting of a callsign, LoTW, QLog, and UDP decodes on a layered map. By Costantino Cerrotta, IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/ya-gt"
license=('GPL3')
provides=('ya-gt')
conflicts=('ya-gt')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/ya-gt/releases/download/v${pkgver}/ya-gt-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('afdb5934aa2af84881d52d36247ba299627fba615e763bc520e8bf76d7db0901')
source_aarch64=("https://github.com/ic8tem/ya-gt/releases/download/v${pkgver}/ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('3cdba6b188f381f2d96d9e65ff2c14160b1e1b60c4cbc44241c45b31372feb97')
noextract=("ya-gt-${pkgver}-1-x86_64.pkg.tar.zst" "ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-GT/data"
}
