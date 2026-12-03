# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=containerd-shim-spin-bin
pkgver=0.28.0
pkgrel=1
pkgdesc="containerd shim for running Spin applications"
arch=('x86_64' 'aarch64')
url="https://github.com/spinframework/containerd-shim-spin"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/spinframework/containerd-shim-spin/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/containerd-shim-spin-v2-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/containerd-shim-spin-v2-linux-aarch64.tar.gz")
sha256sums=('f8e3418f698c578b0b21b0b1a109e792365d36a88780b215bf4370e8ec22b285')
sha256sums_x86_64=('8d1a8270d11f70e44618fdc3ac47f78f8d76caa489e50a5a38bdd62e4e3cee74')
sha256sums_aarch64=('a067c5f8bbb17eab089ffe604c52630c2b2c923442723b2a3e84255ce00eeaa9')

package() {
  install -Dm755 "containerd-shim-spin-v2" "${pkgdir}/usr/bin/containerd-shim-spin-v2"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
