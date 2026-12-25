# Maintainer: Stephan Düsterhaupt <me at stephanduesterhaupt dot de>
# Maintainer: Ivo Noack <ivo at insonic dot de>

pkgname=cudnn9.12-cuda13.0
pkgver=9.12.0.46
_pkgver=9.12.0
cudaver=12.5
_cudaver=13
_majorver=8
pkgrel=1
pkgdesc="NVIDIA CUDA Deep Neural Network library"
options=(!strip staticlibs)
arch=('x86_64')
url="https://developer.nvidia.com/cuDNN"
license=('LicenseRef-NVIDIA-cuDNN')
conflicts=('cudnn' 'cudnn9.3-cuda12.5' 'cudnn9.10-cuda12.5')
depends=('cuda=13.0')
# To figure out these URLs, check out the Dockerfiles at
# https://gitlab.com/nvidia/container-images/cuda/-/tree/master/dist for the appropriate cuda version
# or make an NVIDIA Developer account.
# Alternatively, check https://github.com/pytorch/builder/blob/master/common/install_cuda.sh
source=("https://developer.download.nvidia.com/compute/cudnn/redist/cudnn/linux-x86_64/cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz"
        "NVIDIA_SLA_cuDNN_v2022-02-22.md")

sha512sums=('b276a135e63a68b7f7ec45c7e50985e570c3f62b861ac619756f16cfbd94c281bad91524ea9dc10771e17b44e220c32c513924e694153b9e739cead981126a8c'
            '9c9b9994d067fcfbbee073175920d6a435672dddb0024e7850ecabea3118c432f9aa814490731577cbe5fe7103c9fbe256ba7735aa8bbf70989db6307d5e30ea')

noextract=("cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz")

package() {
  mkdir -p "${pkgdir}"/usr/share/licenses/
  tar xf cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz --strip-components 1 -C "${pkgdir}/usr"

  #mv "${pkgdir}"/usr/lib64 "${pkgdir}"/usr/lib

  install -Dm644 \
      "${srcdir}"/NVIDIA_SLA_cuDNN_v2022-02-22.md \
      "${pkgdir}"/usr/share/licenses/${pkgname}/NVIDIA_SLA_cuDNN_v2022-02-22.md

  mv "${pkgdir}"/usr/LICENSE "${pkgdir}"/usr/share/licenses/${pkgname}/LICENSE
}

# vim: ts=2 sw=2 ft=sh syn=sh et
