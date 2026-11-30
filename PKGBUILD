# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pzmod-bin
pkgver=3.2.0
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
sha256sums_x86_64=('089dc32135b14a3d9025ce76f4c854d635b386165affcabb30f85c5cba87d5a9')
sha256sums_aarch64=('406441fa5cbe94e13c4ad317ff79976cd9bf3c54faace18ae7bb5f20eb6b2b63')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/pzmod"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
