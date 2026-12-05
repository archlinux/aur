# Maintainer: lucas007 <lucaszhou007@163.com>

# MinerU pins docvortex>=0.6.24,<0.7; 0.6.26 is the last 0.6.x release.
# 0.7.0 would break the MinerU constraint, so lilac tracks the 0.6.x API feed.
pkgname=python-docvortex
_name=docvortex
pkgver=0.6.26
pkgrel=2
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
source=("https://files.pythonhosted.org/packages/58/80/00a748f426357529db8150052b0c7a4efd54afbde11d0483781b74a30092/docvortex-0.6.26-cp311-abi3-manylinux_2_28_x86_64.whl")
sha512sums=('dbc94f88469ff4fc5539b8f3d2600ce6a59f131b653509747170cc03d1d09b2fafabaca09b5d8b2eabf206da5b741a03fb9c194d0f2545558aae6bf8b5c3c0a1')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl
  # Wheel licenses land in .dist-info/licenses; namcap expects upstream
  # license files directly under /usr/share/licenses/<pkgname>/.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-cp311-abi3-manylinux_2_28_x86_64.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE.md"
  )
}
