# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Control deck CLI/TUI for MOSS-AI (streaming chat, lane manager, probes,
# benchmarks, and `moss-ai code`).

pkgname=moss-ai-cli
pkgver=1.0.1
pkgrel=1
pkgdesc="The beautiful, customisable control deck for the moss-ai model — TUI dashboard, streaming chat, lane manager, probes and benchmarks."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-ai-cli"
license=('MIT')
depends=('python>=3.11' 'python-rich' 'python-typer')
optdepends=('moss-ai: local MOSS-AI runtime and Pure-MOSS coding agent backend')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-ai-cli-v${pkgver}.tar.gz")
sha256sums=('3a43b96f547b93a53316733e102ec97292fe0ff44618f102d27b9e68d516ba75')

build() {
  cd "moss-ai-cli-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "moss-ai-cli-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
