# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

pkgname=rapidocr-pp-ocrv6-onnx-small
pkgver=3.9.2
pkgrel=1
url="https://rapidai.github.io/RapidOCRDocs/latest/"
pkgdesc="RapidOCR PP-OCRv6 ONNX models (small)"
arch=("any")
license=("Apache-2.0")
source=(
  "rec.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/rec/PP-OCRv6_rec_small.onnx"
  "det.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/det/PP-OCRv6_det_small.onnx"
  "dict.txt::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/paddle/PP-OCRv6/rec/PP-OCRv6_rec_small/ppocrv6_dict.txt"
)
sha512sums=(
  "13730175cd60dec28864104f206a5db1eadb99a9559bce61fe68692e8af612ba699190c18d78db76d2b1d8a8f429417f8e87a2d484a02215b0de3f015001ce0c"
  "5e1dd3d48a4685e91863095af6544328cac537395b9d04da268e07ab57e1463567c3a71da3ea80c7157a6f17b8d1e8057122b17f9def1aa1b6571ca769ef9a30"
  "6afe2d7cd0d749678dd278e6853bf8624992e66fe7c6585c20840071cf021e1b79fd2c064a990f794ad5fcda7580206d9e68509791642d5cc1118cc422d4c92e"
)

package() {
  DIRECTORY="$pkgdir/usr/share/rapidocr/pp-ocrv6/small"

  install -Dm644 "$srcdir/rec.onnx" "$DIRECTORY/rec.onnx"
  install -Dm644 "$srcdir/det.onnx" "$DIRECTORY/det.onnx"
  install -Dm644 "$srcdir/dict.txt" "$DIRECTORY/dict.txt"
}
