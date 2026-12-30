# Maintainer: matthias
pkgname=llmster-bin
pkgver=0.0.27
_uprel=1
_upver="${pkgver}-${_uprel}"
pkgrel=1
pkgdesc="LM Studio's headless daemon"
arch=('x86_64' 'aarch64')
url="https://lmstudio.ai/docs/developer/core/headless_llmster"
license=('custom')
depends=('glibc' 'gcc-libs')
options=('!strip' '!debug')
provides=('llmster')
conflicts=('llmster' 'lmstudio')
install="${pkgname}.install"

# Append "+cuda12" for the CUDA 12 bundle.
source=("${pkgname}-${_upver}-x86_64.tar.gz::https://llmster.lmstudio.ai/download/${_upver}-linux-x64.full.tar.gz")
noextract=("${pkgname}-${_upver}-x86_64.tar.gz")
sha512sums=('58bcbb74cb23230e0ce0a97ab62d9429b3d5eeab7c9e465fb6d279169c35dd47459dccc7b4965e05666cf741e5c9cdcc261bc7874550fee5d19af35f1774d219')

prepare() {
  # The tarball has no top-level directory, so unpack it into its own folder.
  rm -rf bundle
  mkdir bundle
  bsdtar -xf "${pkgname}-${_upver}-${CARCH}"*.tar.gz -C bundle
}

package() {
  install -d "${pkgdir}/opt/llmster" "${pkgdir}/usr/bin"
  cp -a bundle/. "${pkgdir}/opt/llmster/"
  ln -s /opt/llmster/llmster "${pkgdir}/usr/bin/llmster"
}
