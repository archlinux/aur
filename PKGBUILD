# Contributor: Costantino IC8TEM
# Maintainer: Simona <simona.pisano.70@gmail.com>
pkgname=ya-contest-git
pkgver=0.9.4
pkgrel=1
pkgdesc="Logger for HF and VHF contests, multi-platform. A single window that adapts to the screen. by Costantino IC8TEM (precompiled)"
arch=('x86_64' 'aarch64')
url="https://github.com/ic8tem/YA-CONTEST"
license=('GPL-3.0-only')
provides=('ya-contest')
conflicts=('ya-contest')
options=('!strip')
source_x86_64=("https://github.com/ic8tem/YA-CONTEST/releases/download/v${pkgver}/ya-contest-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums_x86_64=('1337bb8ae31adaa8c56d41c48612a9b0d4a113a0b7010d7afb3bc548ad54f998')
source_aarch64=("https://github.com/ic8tem/YA-CONTEST/releases/download/v${pkgver}/ya-contest-${pkgver}-1-aarch64.pkg.tar.zst")
sha256sums_aarch64=('7a57613078602b894205ffbee3fac449a504ffafa36baf7e8a54e42fb0da1315')
noextract=("ya-contest-${pkgver}-1-x86_64.pkg.tar.zst" "ya-contest-${pkgver}-1-aarch64.pkg.tar.zst")

package() {
    tar --use-compress-program=unzstd -xf "${srcdir}/ya-contest-${pkgver}-1-${CARCH}.pkg.tar.zst" -C "${pkgdir}"
    rm -f "${pkgdir}/.PKGINFO" "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.INSTALL"
    install -dm1777 "${pkgdir}/opt/ya-contest/data"
}
