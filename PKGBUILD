# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=llama-v-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Command-line GGUF LLM inference engine written in V (prebuilt binary)"
arch=('x86_64')
url="https://vlang-science.github.io/llama.v/"
license=('MIT')
depends=('glibc')
optdepends=(
  'vulkan-icd-loader: Vulkan runtime for GPU-accelerated builds'
  'ffmpeg: Video frame extraction support for multimodal GGUF models'
)
provides=('llama-v')
conflicts=('llama-v')
options=('!strip' '!debug')
source_x86_64=("llama-v-${pkgver}-linux-x86_64-cpu.tar.gz::https://github.com/vlang-science/llama.v/releases/download/v${pkgver}/llama-v-linux-x86_64-cpu.tar.gz")
sha256sums_x86_64=('5eb7094ad7bbab320b5e27ef496f12b86ab336f847c9dfaa90a9ff0627450471')

package() {
  local root="${srcdir}/llama-v-linux-x86_64-cpu"

  install -Dm755 "${root}/llama-v" "${pkgdir}/usr/bin/llama-v"
  install -Dm644 "${root}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  if [[ -d "${root}/licenses" ]]; then
    install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}/thirdparty"
    cp -a "${root}/licenses/." "${pkgdir}/usr/share/licenses/${pkgname}/thirdparty/"
  fi

  if [[ -d "${root}/models" ]]; then
    install -dm755 "${pkgdir}/usr/share/llama-v/models"
    cp -a "${root}/models/." "${pkgdir}/usr/share/llama-v/models/"
  fi
}
