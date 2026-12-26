# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=vulpi
pkgver=0.25.0
pkgrel=1
pkgdesc="Cross-platform desktop application framework CLI written in V (source build)"
arch=('x86_64' 'aarch64')
url="https://vulpi-apps.github.io/"
license=('MIT')
depends=('glibc')
# The V compiler is built from the exact commit the release pipeline uses
# (V_PIN in vulpi's release workflow), bootstrapped from the matching pinned
# vlang/vc snapshot, instead of the rolling distro `vlang` package.
makedepends=('gcc' 'make')
optdepends=(
  'webkit2gtk-4.1: WebKitGTK 4.1 runtime for building and running Vulpi desktop apps'
  'gtk3: GTK 3 windowing toolkit for Vulpi desktop apps'
)
provides=('vulpi')
conflicts=('vulpi-bin')
_vcommit=4446856e74ef128041009d756a0edbf8967a7130
_vccommit=57198790d98d7f5d5099a22d062945eb64a128d2
source=("vulpi-${pkgver}.tar.gz::https://github.com/vulpi-apps/vulpi/archive/refs/tags/v${pkgver}.tar.gz"
        "v-${_vcommit}.tar.gz::https://github.com/vlang/v/archive/${_vcommit}.tar.gz"
        "vc-${_vccommit}.tar.gz::https://github.com/vlang/vc/archive/${_vccommit}.tar.gz")
sha256sums=('9be8fe30d6bdd31cd10874f7eac0dc4d061ee0e7f955a4f7ef98c959703f8834'
            '7692290b34d049808aaa65b3fc6051a14795e32063154fb297ef00f1f6c82123'
            '3cb5400a1b6957fd8af5425fe7faecaea6397bcef3b23fc5ca8a20c14606c79f')

build() {
  # Build the pinned V compiler offline from the pinned vc bootstrap snapshot.
  rm -rf "${srcdir}/v-${_vcommit}/vc"
  mv "${srcdir}/vc-${_vccommit}" "${srcdir}/v-${_vcommit}/vc"
  make -C "${srcdir}/v-${_vcommit}" local=1 CC=gcc

  cd "${srcdir}/vulpi-${pkgver}" || return 1
  mkdir -p "${srcdir}/.vmodules"
  ln -sfn "${srcdir}/vulpi-${pkgver}" "${srcdir}/.vmodules/vulpi"
  VMODULES="${srcdir}/.vmodules" "${srcdir}/v-${_vcommit}/v" -no-parallel -prod -cc gcc -o vulpi cmd/vulpi/
}

package() {
  cd "${srcdir}/vulpi-${pkgver}" || return 1
  install -Dm755 vulpi "${pkgdir}/usr/bin/vulpi"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
