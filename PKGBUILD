# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU 4.4.0 pins docvortex>=0.8.1,<0.9; 0.8.3 is the current 0.8.x release.
# lilac tracks the 0.8.x API feed.
pkgname=python-docvortex
_name=docvortex
pkgver=0.8.12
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
source=("https://files.pythonhosted.org/packages/7f/4c/6814d92a988fd5e7697f2927bbae87c52167731b54455f80f09ca7ac7816/docvortex-0.8.12-cp311-abi3-manylinux_2_28_x86_64.whl")
sha512sums=('2b16dccbd561b6139aef35312bb4742b887eadae38ccc989ff19d42ef205723670ee55c94ae70be03d3744190298e0fb3e2d82ba0c06362d76f7a3eb51d73c63')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl
  # Wheel licenses land in .dist-info/licenses; namcap expects upstream
  # license files directly under /usr/share/licenses/<pkgname>/.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE.md"
  )
}
