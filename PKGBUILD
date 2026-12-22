# Maintainer: Michał Walenciak <michalwalenciak@gmail.com>

pkgname=strata-terminal
pkgver=0.2.38
pkgrel=2
pkgdesc='Terminal and local API frontend for Strata inference engines'
arch=('any')
url='https://github.com/Niko1221/Strata'
license=('MIT')
depends=(
  'python'
  'python-jinja'
  'python-numpy'
  'python-pillow'
  'python-psutil'
  'python-regex'
  'python-requests'
  'python-tqdm'
  'python-yaml'
  'python-zstandard'
  'strata-engine-provider'
)
optdepends=(
  'nodejs: run MCP servers from the web interface'
  'python-textual: interactive terminal interface'
)
provides=("strata=${pkgver}")
conflicts=(
  'strata-bin'
  'strata-engine-bin'
  'strata-engine-git'
  'strata-rocm<0.2.28-1'
  'strata-terminal-bin'
)
source=(
  "${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
  'stage-terminal.py'
  'strata-launcher'
)
sha256sums=('fab52f3218c0f99d58650f1694be0d452bdf4cc97a0646fa9b1faed00a96827e'
            'b57a2cc65d3d2e56f1e1b57107908eb59ac45047bcaf73d8518798f1fba8c3d5'
            '1eb983b395a66a638096afa51b8b23cdd262042dea8df7e9a570a924a95b7388')

package() {
  local app_root="$pkgdir/usr/lib/strata-terminal"

  python stage-terminal.py "Strata-${pkgver}" "$app_root"
  install -Dm755 strata-launcher "$pkgdir/usr/bin/strata"
  install -Dm644 "Strata-${pkgver}/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
