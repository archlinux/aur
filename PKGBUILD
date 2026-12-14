# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=qubit-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Native desktop client for Kubernetes clusters and SSH hosts"
arch=('x86_64' 'aarch64')
url="https://github.com/loopyreviews/qubit"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('vulkan-driver: GPU rendering'
            'xdg-utils: open links and files')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_dl}/qubit_${pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_dl}/qubit_${pkgver}_arm64.deb")
noextract=("${pkgname}-${pkgver}-x86_64.deb" "${pkgname}-${pkgver}-aarch64.deb")
sha256sums_x86_64=('fe39195558400007d21679d37130703ae5af5c27350983053120549546dc656b')
sha256sums_aarch64=('0c65abf887afbcdd4f0eca710b9f759196a025946a5dd3eda26c08ea5bf08272')

package() {
  bsdtar -xOf "${pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
}
