# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=vkd3d-proton-clang-v4-bin
pkgver=3.2
pkgrel=2
pkgdesc="Argonforge Clang-built vkd3d-proton for x86-64-v4 (prebuilt)"
arch=('x86_64')
url="https://github.com/argonforge/vkd3d-proton-builds"
license=('MIT')
depends=('vulkan-icd-loader' 'bash')
options=('!strip')
source=("vkd3d-proton-${pkgver}-x86-64-v4.tar.zst::https://github.com/argonforge/vkd3d-proton-builds/releases/download/v${pkgver}/vkd3d-proton-${pkgver}-x86-64-v4.tar.zst"
        "LICENSE::https://raw.githubusercontent.com/argonforge/vkd3d-proton-builds/master/LICENSE")
sha256sums=('68c54ae5deee9f658af0e87c1a243899412e055ef8968121f6d2e2d4f4658f59'
            '01470cea2f6856abfbdc6702a6e59d390d39804457fb91ed8b8e147c0dd9b701')

package() {
  cd "${srcdir}"

  install -D -t "${pkgdir}/usr/share/vkd3d-proton/x86" vkd3d-proton-${pkgver}/x86/*
  install -D -t "${pkgdir}/usr/share/vkd3d-proton/x64" vkd3d-proton-${pkgver}/x64/*
  install -Dm755 vkd3d-proton-${pkgver}/setup_vkd3d_proton.sh \
      -t "${pkgdir}/usr/share/vkd3d-proton/"

  install -d "${pkgdir}/usr/bin"
  ln -s /usr/share/vkd3d-proton/setup_vkd3d_proton.sh \
      "${pkgdir}/usr/bin/setup_vkd3d_proton"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
