# Maintainer: cam <cam@legitbiz.xyz>
pkgname=unredact-tools
pkgver=0.2.1
pkgrel=1
pkgdesc="See what metadata and hidden content your files leak, then scrub them locally"
arch=('any')
url="https://unredact.tools"
license=('MIT')
depends=('python' 'python-lxml' 'python-pikepdf' 'python-pillow' 'python-pymupdf')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('ffmpeg: video/audio metadata scrubbing' 'tesseract: OCR inspection')
source=("unredact_tools-0.2.1.tar.gz::https://files.pythonhosted.org/packages/27/2c/a0cfad19f497e24a5a5d80147d66d883077a6c429068e5ee2a138e29f9f3/unredact_tools-0.2.1.tar.gz")
sha256sums=('65b8c38c94a23425fd3ca9b34d4d39b9847ee04e9143a80421a2bee2ceddfe19')

build() {
    cd "unredact_tools-0.2.1"
    python -m build --wheel --no-isolation
}

package() {
    cd "unredact_tools-0.2.1"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/unredact-tools/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/unredact-tools/README.md"
}
