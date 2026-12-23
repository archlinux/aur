pkgname=python-pdf-inspector-bin
pkgver=1.27.2
pkgrel=1
pkgdesc="Python bindings for fast PDF inspection, classification and text extraction (binary release)"
arch=('x86_64')
url="https://github.com/firecrawl/pdf-inspector"
license=('MIT' 'BSD-3-Clause')
depends=('ca-certificates' 'gcc-libs' 'glibc' 'python')
makedepends=('python-installer')
optdepends=('libpdfium: PDF page rendering for OCR'
            'onnxruntime>=1.27.0: CPU OCR inference')
provides=("python-pdf-inspector=${pkgver}")
conflicts=('python-pdf-inspector' 'python-pdf-inspector-git')
options=('!strip' '!debug')
source=("https://files.pythonhosted.org/packages/9c/10/c63e0ecac32f0d1d92c70d0a6abae67d643d36c67ccb929852c32462589e/pdf_inspector-1.27.2-cp38-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl"
        LICENSE-bcmaps)
noextract=("${source[0]##*/}")
sha256sums=('2da8c47325399a83a386f66f33f1dc1a5a44b6c845e1cb6d1c863540005a1b81'
            'aa92ab5a472974865a96fd4a4e9c13bb41bf6fe1b309cb6b8da48bc9e19839a2')

package() {
  python -m installer --destdir="${pkgdir}" --prefix=/usr "${noextract[0]}"
  install -Dm644 LICENSE-bcmaps "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-bcmaps"
  install -Dm644 "${pkgdir}"/usr/lib/python*/site-packages/pdf_inspector-*.dist-info/licenses/LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
