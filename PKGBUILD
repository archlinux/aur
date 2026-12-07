# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from SubQ Savant 1.4 Free.
pkgname=vkd3d-proton-clang-v4-bin
pkgver=3.2
pkgrel=1
pkgdesc="Argonforge Clang-built vkd3d-proton for x86-64-v4 (prebuilt)"
arch=('x86_64')
url="https://github.com/argonforge/vkd3d-proton-builds"
license=('MIT')
depends=('vulkan-icd-loader' 'bash')
options=('!strip')
source=("vkd3d-proton-${pkgver}-x86-64-v4.tar.zst::https://github.com/argonforge/vkd3d-proton-builds/releases/download/v${pkgver}/vkd3d-proton-${pkgver}-x86-64-v4.tar.zst")
sha256sums=('68c54ae5deee9f658af0e87c1a243899412e055ef8968121f6d2e2d4f4658f59')
package() {
  cd "${srcdir}"
  bsdtar xf vkd3d-proton-${pkgver}-x86-64-v4.tar.zst -C "${pkgdir}"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
