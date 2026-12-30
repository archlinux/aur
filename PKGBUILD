# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-gt-git
pkgver=1.6.0
pkgrel=1
pkgdesc="YA-GT: spotting of a callsign, LoTW, QLog, and UDP decodes on a layered map. By Costantino Cerrotta, IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/ya-gt"
license=('GPL3')
provides=('ya-gt')
conflicts=('ya-gt')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/ya-gt/releases/download/v${pkgver}/ya-gt-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('9bacff75fd2e07aa79e5263b2f48ee7a6426eb5101e280084d22b779c62ef496')
source_aarch64=("https://github.com/ic8tem/ya-gt/releases/download/v${pkgver}/ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('813f9c51b3145e3026173ad0ce642e3df1a1de55b303d737c2c7f542b9d48ef8')
noextract=("ya-gt-${pkgver}-1-x86_64.pkg.tar.zst" "ya-gt-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-gt-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm777 "${pkgdir}/opt/YA-GT/data"
}
