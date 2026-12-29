# Maintainer: InfectedResearch <crotchinfection at gmail dot com>

pkgname=frackground
pkgver=0.1.0_alpha.6
pkgrel=1
pkgdesc='Linux-first OBS Studio background removal and auto greenscreen plugin'
arch=('x86_64')
url='https://github.com/infectedresearch/obs-frackground'
_srcname=obs-frackground
license=('GPL-3.0-or-later')
depends=('obs-studio' 'onnxruntime' 'gcc-libs' 'glibc')
optdepends=('onnxruntime-cuda: realtime NVIDIA matting')
makedepends=('cmake' 'pkgconf')
provides=('obs-frackground')
conflicts=('obs-frackground')
replaces=('obs-frackground')
install="${pkgname}.install"
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver/_/-}.tar.gz"
  'rvm_mobilenetv3_fp16.onnx::https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp16.onnx'
  'rvm_resnet50_fp16.onnx::https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp16.onnx'
  'dav2_small_fp16.onnx::https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model_fp16.onnx'
  'MaskRCNN-12-int8.onnx::https://github.com/onnx/models/raw/main/validated/vision/object_detection_segmentation/mask-rcnn/model/MaskRCNN-12-int8.onnx'
)
sha256sums=(
  '759f7155c97d2e7dab177226ac998e9dbf8b60d97e2096fe347fe2809edc0e4d'
  '6a0d5ce6cc17702613be548559879b4521ed424cfe14ddc48d1acaa44d616f64'
  'a9266f5046411d604bbff38e18c54bf8c70d85d93bbc400564697590f5712738'
  '2df6223f206b5164e21f664ace61dabeb9bb6a49b8b5a3e00510b4807d0f5b04'
  '4409935e855719fd6cd986f7ec2a3de840d0bd9c9cf7a0cba84ce95377f5b476'
)

prepare() {
  cd "${srcdir}/${_srcname}-${pkgver/_/-}"
  install -Dm644 "${srcdir}/rvm_mobilenetv3_fp16.onnx" models/rvm_mobilenetv3_fp16.onnx
  install -Dm644 "${srcdir}/rvm_resnet50_fp16.onnx" models/rvm_resnet50_fp16.onnx
  install -Dm644 "${srcdir}/dav2_small_fp16.onnx" models/dav2_small_fp16.onnx
  install -Dm644 "${srcdir}/MaskRCNN-12-int8.onnx" models/MaskRCNN-12-int8.onnx
}

build() {
  cmake \
    -S "${srcdir}/${_srcname}-${pkgver/_/-}" \
    -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

check() {
  ./build/frackground-probe "${srcdir}/rvm_mobilenetv3_fp16.onnx" cpu
  ./build/frackground-probe "${srcdir}/MaskRCNN-12-int8.onnx" maskrcnn cpu
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  cd "${srcdir}/${_srcname}-${pkgver/_/-}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md RELEASE.md THIRD_PARTY_NOTICES.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
