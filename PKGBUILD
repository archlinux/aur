# Maintainer: gimgiwer <gimgiwer@gmail.com>
pkgname=codex-desktop-patcher
pkgver=2026.12.19
pkgrel=7
pkgdesc='ASAR patcher for Linux Codex Desktop (Fast mode and codex-lb dictation)'
arch=('any')
url='https://github.com/gimgiwer/codex-desktop-patcher'
license=('GPL-3.0-or-later')
provides=('codex-desktop-patcher')
conflicts=('codex-desktop-patcher-bin' 'codex-desktop-patcher-git')
depends=('python')
optdepends=('chatgpt-desktop: target Codex Desktop installation')
checkdepends=('python-pytest')
install="$pkgname.install"
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d6b121b19327895c1d4d9cfd3f796895ce3d793e2343e969610a19d23892b1fc')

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
