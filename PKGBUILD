# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

pkgname=rapidocr-pp-ocrv6-onnx-tiny
pkgver=3.9.2
pkgrel=1
url="https://rapidai.github.io/RapidOCRDocs/latest/"
pkgdesc="RapidOCR PP-OCRv6 ONNX models (tiny)"
arch=("any")
license=("Apache-2.0")
source=(
  "rec.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/rec/PP-OCRv6_rec_tiny.onnx"
  "det.onnx::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/onnx/PP-OCRv6/det/PP-OCRv6_det_tiny.onnx"
  "dict.txt::https://huggingface.co/DjB314/RapidOCR/resolve/main/v$pkgver/paddle/PP-OCRv6/rec/PP-OCRv6_rec_tiny/ppocrv6_tiny_dict.txt"
)
sha512sums=(
  "2125279dda57ad570cc13e73d3e191246a67041ebae62ca2faf5c2456d53fe21fd3a13f7ca50baf60ad9f2171f8de8432d4cf07c40e304fdd8565eb5be55009a"
  "dc54a9462845fb8688f9681bce78328eebb97481bb07d4122810444f20840b833d21f4e175cfbc354b62c2ae14254399fc2fb3ff8344257d1b711dad9b08cc87"
  "9ad32c24a91ff265ae475efdb51e596bf66718174593803a0d32b823219fd7838c060a9aec2ddb2ce8951c7249cc3da0198e5dc02ec5056b4e3cbd722ca47ad4"
)

package() {
  DIRECTORY="$pkgdir/usr/share/rapidocr/pp-ocrv6/tiny"

  install -Dm644 "$srcdir/rec.onnx" "$DIRECTORY/rec.onnx"
  install -Dm644 "$srcdir/det.onnx" "$DIRECTORY/det.onnx"
  install -Dm644 "$srcdir/dict.txt" "$DIRECTORY/dict.txt"
}
