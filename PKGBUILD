# Maintainer: korimitsu <korimitsu_aur.wackiness926@passinbox.com>
# Based on PKGBUILD by:
# Based on dislocker PKGBUILD maintained by: Rafal Malachowicz <k5hv@archlinux.info>
# Based on dislocker PKGBUILD maintained by: mrxx <mrxx at cyberhome dot at>

_pkgname=dislocker
pkgname=dislocker-patched
pkgver=0.7.4.r24.ge1074f3
pkgrel=1
pkgdesc="FUSE driver to read/write Windows' BitLocker-ed volumes. May include patches from Issues and PRs from official Aorimn/dislocker. Added aarch64."
arch=('i686' 'x86_64' 'aarch64')
url="https://github.com/Aorimn/dislocker"
license=('GPL-2.0-or-later')
depends=('mbedtls3' 'fuse3' 'ruby')
makedepends=('git' 'cmake')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
optdepends=('ntfs-3g: NTFS file system support')
source=(
  'git+https://github.com/Aorimn/dislocker.git#commit=e1074f33487bd64ef14b9acba4d86b0fe878f8f8'
)
sha512sums=('bba78527254fa300ce1866234c3d8e4a58a62eb11ba7f8b6b0af53bf0dcd028bab7456701c08a1b3b69d4de47ad2d4947c7d097bbb6b64f5bf66e5784750bc7e')

pkgver() {
  cd "$srcdir/${_pkgname}"
  git describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g' | sed 's/^v//'
}

build() {
  cd "$srcdir/${_pkgname}"

  cmake -DCMAKE_INSTALL_PREFIX=/usr \
        -DMbedTLS_DIR=/usr/lib/mbedtls3/cmake/MbedTLS \
        -Dlibdir=/usr/lib \
        -DCRYPTO_BACKEND=mbedtls \
        -DWITH_RUBY=ON \
        -DBUILD_TESTING=ON \
        -DWARN_FLAGS:STRING="-Wall -Wextra" \
        .
  make
}

check() {
  ctest --test-dir "$srcdir/${_pkgname}" --output-on-failure
}

package() {
  cd "${srcdir}/${_pkgname}"
  make DESTDIR="${pkgdir}/" install

  install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README"
  install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${_pkgname}/CHANGELOG"
  install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
