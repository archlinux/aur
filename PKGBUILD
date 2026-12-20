# Maintainer: yznnyz <yzniu1@gmail.com>
pkgname=ultimatevocalremovergui
_repo=ultimatevocalremovergui
pkgver=6.0.3
pkgrel=1
pkgdesc='Ultimate Vocal Remover 6: PySide6 desktop app and CLI for AI music source separation'
arch=('any')
url='https://github.com/Anjok07/ultimatevocalremovergui'
license=('MIT')
depends=(
  'pyside6'
  'python'
  'python-beartype'
  'python-einops'
  'python-julius-git'
  'python-librosa'
  'python-matchering'
  'python-ml-collections'
  'python-natsort'
  'python-numpy'
  'python-onnx'
  'python-onnx2pytorch'
  'python-onnxruntime'
  'python-packaging'
  'python-pytorch'
  'python-resampy'
  'python-rotary-embedding-torch'
  'python-samplerate'
  'python-scipy'
  'python-soundfile'
  'python-soxr'
  'python-spafe'
  'python-torchaudio'
  'python-tqdm'
  'python-yaml'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=(
  'ffmpeg: MP3 export and additional audio formats'
  'rubberband: Time Stretch and Change Pitch audio tools'
  'python-diffq: quantized Demucs models'
)
provides=('uvr6')
conflicts=('uvr6')
source=(
  "${_repo}-${pkgver}.tar.gz::https://github.com/Anjok07/${_repo}/archive/refs/tags/v${pkgver}.tar.gz"
  'uvr6.desktop'
)
sha256sums=('f328790f3379370f8b4d5157e5b2acd9ecd52d49f40b02003e52ae7e96eff9e9'
            '0a48eed6a53252756721d32d475d4def7bd08120d0b12a395571f4f68e8dccd4')

prepare() {
  cd "${_repo}-${pkgver}"
  # When installed into a read-only system site-packages directory, keep models in user_data_dir/models
  sed -i 's/if not env and models_beside_settings():/if not env and (models_beside_settings() or not os.access(self.base_dir, os.W_OK)):/' uvr6/paths.py
}

build() {
  cd "${_repo}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_repo}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "$srcdir/uvr6.desktop" "$pkgdir/usr/share/applications/uvr6.desktop"
  install -Dm644 uvr6/ui/resources/img/uvr_logo_256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/uvr6.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
