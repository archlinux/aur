# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU 4.4.0 pins docvortex>=0.8.1,<0.9; 0.8.3 is the current 0.8.x release.
# lilac tracks the 0.8.x API feed.
pkgname=python-docvortex
_name=docvortex
pkgver=0.8.11
pkgrel=1
pkgdesc='Fast multi-format document parsing and conversion engine (MinerU dependency)'
arch=('x86_64')
url='https://github.com/opendatalab/DocVortex'
# The wheel's LICENSE.md is the MIT text; declare the license actually shipped.
license=('MIT')
depends=(
  'python'
  'python-click'
  'python-loguru'
  'python-numpy'
  'python-pillow'
  'python-pypdfium2'
  'python-pypdf'
  'python-reportlab'
  'python-pydantic'
  'python-ftfy'
  'python-fonttools'
  'python-beautifulsoup4'
  'python-lxml'
  'python-nh3'
  'python-docx'
  'python-openpyxl'
  'python-olefile'
  'python-pylatexenc'
  'python-latex2mathml'
  'python-ziamath'
  # ROCm inference is mandatory for MinerU's layout/table CV models: pin
  # the -rocm variant, not the generic python-onnxruntime virtual name
  # (which resolves to the CPU build and silently drops GPU inference).
  # The official extra/amdsmi it pulls transitively is harmless: python-amdsmi
  # installs to /opt/amdsmi-py behind a .pth and shares no file with it.
  'python-onnxruntime-rocm'
)
# DOCX/OFD/EPUB rendering paths. All now have AUR packages in this repo.
optdepends=(
  'python-mammoth: DOCX analysis'
  'python-mineru-magika: document type detection (caller-managed ONNX Runtime)'
  'python-resvg_py>=0.5: SVG/OFD vector rasterisation (extra)'
  'python-mathml2omml: DOCX math conversion'
  'python-metafile-render: WMF/EMF embedded image rendering'
  'python-pypptx-with-oxml: PPTX analysis'
)
makedepends=('python-build' 'python-installer' 'python-wheel')
# PyPI publishes only wheels for docvortex; use the manylinux cp311-abi3 build.
# Keep the original wheel filename: python -m installer parses the tags in it.
source=("https://files.pythonhosted.org/packages/3c/7f/1f0c494d5242ac374b2f835667680d8f752a9c0e49e3304b462a7f6997ab/docvortex-0.8.11-cp311-abi3-manylinux_2_28_x86_64.whl")
sha512sums=('99ce3ed792e0bf22ee133eed11c8cb6303d772a28d71bffe76b5d17bfe64687da96b1549efd2e405cf21f74b506750ce2899d672fe4be42624f00a9b80ea9472')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl
  # Wheel licenses land in .dist-info/licenses; namcap expects upstream
  # license files directly under /usr/share/licenses/<pkgname>/.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE.md"
  )
}
