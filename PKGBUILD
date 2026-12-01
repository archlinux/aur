# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pzmod-bin
pkgver=3.2.1
pkgrel=1
pkgdesc="Terminal app and CLI for managing Project Zomboid dedicated-server mods"
arch=('x86_64' 'aarch64')
url="https://github.com/kldzj/pzmod"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kldzj/pzmod/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/pzmod_linux_x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/pzmod_linux_arm64")
sha256sums=('d50e3fbebd7e867e540e6809b5ff7f0c9e8254872694ead779985879173f0d5b')
sha256sums_x86_64=('246ed814a16166552a4b3bb7c0a3c5c4a49dc79cb211235d9fa2c3d573a907d9')
sha256sums_aarch64=('5681ae5bae783c2b6c2de6d08c8fa59625f355715f422cc9b1e54a63ce8eed4c')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/pzmod"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
