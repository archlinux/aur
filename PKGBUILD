pkgname=audiomuse-ai-beat-this-model
pkgver=5.0.0
pkgrel=1
pkgdesc='Beat This! small beat and downbeat tracker ONNX model exported for AudioMuse-AI Smart Fade'
arch=('any')
url='https://github.com/NeptuneHub/AudioMuse-AI'
license=('MIT')

_model_tag="v${pkgver}-model"

source=(
  "beat_this_small-${pkgver}.onnx::https://github.com/NeptuneHub/AudioMuse-AI/releases/download/${_model_tag}/beat_this_small.onnx"
)

sha256sums=('0ccb6f1309426cc7854ec535341e3da6b0355a228a63675c971bde3e93fd9506')

package() {
  install -Dm644 "$srcdir/beat_this_small-${pkgver}.onnx" \
    "$pkgdir/usr/share/audiomuse-ai/beat-this/beat_this_small.onnx"
}
