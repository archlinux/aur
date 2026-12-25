# Maintainer: Stephan Düsterhaupt <me at stephanduesterhaupt dot de>
# Maintainer: Ivo Noack <ivo at insonic dot de>

pkgname=cudnn9.10-cuda12.5
pkgver=9.10.2.21
_cudaver=12
pkgrel=2
pkgdesc="NVIDIA CUDA Deep Neural Network library"
options=(!strip staticlibs)
arch=('x86_64')
url="https://developer.nvidia.com/cuDNN"
license=('LicenseRef-NVIDIA-cuDNN')
provides=("cudnn=${pkgver}")
conflicts=('cudnn' 'cudnn9.3-cuda12.5' 'cudnn9.12-cuda13.0')
depends=('cuda>=12.5' 'cuda<12.6')
# To figure out these URLs, check out the Dockerfiles at
# https://gitlab.com/nvidia/container-images/cuda/-/tree/master/dist for the appropriate cuda version
# or make an NVIDIA Developer account.
# Alternatively, check https://github.com/pytorch/builder/blob/master/common/install_cuda.sh
source=("https://developer.download.nvidia.com/compute/cudnn/redist/cudnn/linux-x86_64/cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz"
        "NVIDIA_SLA_cuDNN_v2022-02-22.md")

sha512sums=('3bb42370ea5be3eade3a3203de3d925ed67169e7c019aee9e5c3e9d77422fd2c3e6682ecb7398e4be20d106b9f29ae8ff3adcdba891e129fbb04a441f165713f'
            '9c9b9994d067fcfbbee073175920d6a435672dddb0024e7850ecabea3118c432f9aa814490731577cbe5fe7103c9fbe256ba7735aa8bbf70989db6307d5e30ea')

noextract=("cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz")

package() {
  mkdir -p "${pkgdir}"/usr/share/licenses/
  tar xf cudnn-linux-x86_64-${pkgver}_cuda${_cudaver}-archive.tar.xz --strip-components 1 -C "${pkgdir}/usr"

  install -Dm644 \
      "${srcdir}"/NVIDIA_SLA_cuDNN_v2022-02-22.md \
      "${pkgdir}"/usr/share/licenses/${pkgname}/NVIDIA_SLA_cuDNN_v2022-02-22.md

  mv "${pkgdir}"/usr/LICENSE "${pkgdir}"/usr/share/licenses/${pkgname}/LICENSE
}

# vim: ts=2 sw=2 ft=sh syn=sh et
