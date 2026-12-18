# Mantenedor: Felipe Alfonso Gonzalez <f.alfonso@res-ear.ch>
pkgname=upd8all
pkgver=0.1.2
pkgrel=1
pkgdesc="Upd8All: Simplify package updates on Arch Linux with one command. Supports Pacman, Yay, and Homebrew."
arch=('x86_64')
url="https://github.com/felipealfonsog/Upd8All"
license=('BSD-3-Clause')
depends=('python' 'pacman' 'sudo')

source=("https://github.com/felipealfonsog/Upd8All/archive/refs/tags/v.${pkgver}.tar.gz")
sha256sums=('13ecdc1e07dc6ff4a2eb2442fb3fc001e24fb9c8482a569f42fda6b5c7e1ed26')


package() {
  cd "$srcdir/Upd8All-v.$pkgver"
  install -Dm644 src/upd8all_updater.py "$pkgdir/usr/lib/upd8all/upd8all.py"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/upd8all/LICENSE"
  install -d "$pkgdir/usr/bin"
  printf '%s\n' '#!/bin/sh' 'exec /usr/bin/python -u /usr/lib/upd8all/upd8all.py "$@"' > "$pkgdir/usr/bin/upd8all"
  chmod 755 "$pkgdir/usr/bin/upd8all"
}
