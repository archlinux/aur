# Generated from verified aros-tools release manifests.
# Source commit: 255933b93b16d734e1120277212b63bbde170128
pkgname=aros-tools-bin
pkgver=0.6.23
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.23/aros-tools-v0.6.23-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('5bcd91ed4953a22407f658da1362c08c2b15da5b072eb84428ef306255d43eda')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.23/aros-tools-v0.6.23-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('f50c047141082563ae46568811e82cd39b81ac8fa1acb8aef06c36da02dfacbe')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.23-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
