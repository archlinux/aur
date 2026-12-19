# Maintainer: gimgiwer <gimgiwer@gmail.com>
pkgname=codex-desktop-patcher
pkgver=2026.12.19
pkgrel=1
pkgdesc='ASAR patcher for Linux Codex Desktop (Fast mode and codex-lb dictation)'
arch=('any')
url='https://github.com/gimgiwer/codex-desktop-patcher'
license=('GPL-3.0-or-later')
depends=('python')
optdepends=('chatgpt-desktop: target Codex Desktop installation')
checkdepends=('python-pytest')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('087b086d8021005a493e8b93cfe74dd4fb771694f089840810700b490f5d3462')

check() {
  cd "$pkgname-$pkgver"
  python -m py_compile codex-desktop-patcher
  PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 pytest -v tests/test_patcher.py
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm 0755 codex-desktop-patcher "$pkgdir/usr/bin/codex-desktop-patcher"
  install -Dm 0644 hooks/95-codex-desktop-patcher.hook "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  sed -i 's|^Exec = /usr/local/bin/codex-desktop-patcher|Exec = /usr/bin/codex-desktop-patcher|' \
    "$pkgdir/usr/share/libalpm/hooks/95-codex-desktop-patcher.hook"
  install -Dm 0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
