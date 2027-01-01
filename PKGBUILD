# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Control deck CLI/TUI for MOSS-AI & MOSS-Frontier v7.0 (streaming & verified
# chat, moss-mini coding agent, lane manager, probes, benchmarks, and rofi launchers).

pkgname=moss-ai-cli
pkgver=1.1.0
pkgrel=1
pkgdesc="The beautiful, customisable control deck for MOSS-AI & MOSS-Frontier v7.0 — TUI dashboard, verified chat, moss-mini coding agent, lane manager, probes and benchmarks."
arch=('any')
url="https://gitlab.com/Bingusfan360/moss-ai-cli"
license=('MIT')
depends=('python>=3.11' 'python-rich' 'python-typer')
optdepends=(
  'moss-ai: local MOSS-Frontier v7.0 solver, AgentEngineV5, and MOSS Studio backend'
  'bubblewrap: sandboxed local shell and Python verification for moss-mini'
)
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$url/-/archive/v${pkgver}/moss-ai-cli-v${pkgver}.tar.gz")
sha256sums=('6240c87f8de4e1cbfe79968ea6a75452bf9ad438e4058d6490874284749bec48')

build() {
  cd "moss-ai-cli-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "moss-ai-cli-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 packaging/desktop/moss-mini.desktop "$pkgdir/usr/share/applications/moss-mini.desktop"
  install -Dm644 packaging/desktop/moss-ai-tui.desktop "$pkgdir/usr/share/applications/moss-ai-tui.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
