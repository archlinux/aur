# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

pkgname=rapidocr-pp-ocrv6-onnx-medium
pkgver=3.9.2
pkgrel=1
url="https://rapidai.github.io/RapidOCRDocs/latest/"
pkgdesc="RapidOCR PP-OCRv6 ONNX models (medium)"
arch=("any")
license=("Apache-2.0")
source=(
  "rec.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/rec/PP-OCRv6_rec_medium.onnx"
  "det.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/det/PP-OCRv6_det_medium.onnx"
  "dict.txt::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/paddle/PP-OCRv6/rec/PP-OCRv6_rec_medium/ppocrv6_dict.txt"
)
sha512sums=(
  "5e0d6c68b6779f9779ba9f4f4d1fd67848688c3356afaa85fbe21730d493de43c97369e63de986353959073a67d06e868ca92e97e0d469ee5f148194cf7de74e"
  "60d573f863f11d3c8fa31cb13d6ffd5edfd19e8f573bd5c0872e6985df835382e1c06c28a042794de869b4f47c23421be8486f991f4f81216ef678bab78e1952"
  "6afe2d7cd0d749678dd278e6853bf8624992e66fe7c6585c20840071cf021e1b79fd2c064a990f794ad5fcda7580206d9e68509791642d5cc1118cc422d4c92e"
)

package() {
  DIRECTORY="$pkgdir/usr/share/rapidocr/pp-ocrv6/medium"

  install -Dm644 "$srcdir/rec.onnx" "$DIRECTORY/rec.onnx"
  install -Dm644 "$srcdir/det.onnx" "$DIRECTORY/det.onnx"
  install -Dm644 "$srcdir/dict.txt" "$DIRECTORY/dict.txt"
}
