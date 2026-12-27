# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# MOSS-AI (moss_brain): ground-up brain-inspired neural architecture with
# predictive coding, complementary learning systems, metacognition, and
# zero-bf16 compact execution.

pkgname=moss-ai
pkgver=0.4.0
pkgrel=1
pkgdesc="MOSS-AI (moss_brain) — ground-up, brain-inspired neural architecture with predictive coding, complementary learning systems, metacognition, and zero-bf16 compact execution."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-ai"
license=('MIT')
depends=('python>=3.11' 'python-pytorch' 'python-numpy' 'python-safetensors' 'python-requests')
optdepends=(
  'python-pyside6: MOSS desktop GUI (moss-desktop)'
  'python-rich: TUI output formatting'
  'python-textual: interactive TUI'
  'moss-language: native MOSS DSL strategy evaluation'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-ai-v${pkgver}.tar.gz")
sha256sums=('0f53ea19c1b5703d3553dbc1baaf9e951ea1091f12541f65d293f2cada1f4341')

build() {
  cd "moss-ai-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "moss-ai-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
