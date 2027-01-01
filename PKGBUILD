# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=yaec-git
pkgver=1.9.25
pkgrel=1
pkgdesc="YAEC - Yet Another EME Calc: posizione della Luna, finestre di puntamento, bilancio del collegamento EME, rumore del cielo e del Sole. By Costantino IC8TEM. (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YAEC"
license=('GPL3')
provides=('yaec')
conflicts=('yaec')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YAEC/releases/download/v${pkgver}/yaec-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('9d395e5b1ddf060a6cf08b8649c6d8a363ff2527668f944ae434f7e86067b67b')
source_aarch64=("https://github.com/ic8tem/YAEC/releases/download/v${pkgver}/yaec-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('54928d4ce9d7c8b4578801d1f573741f262967bd7ab85f4d0abfcb44b2bacff4')
noextract=("yaec-${pkgver}-1-x86_64.pkg.tar.zst" "yaec-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/yaec-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
}
