# Generated from verified aros-tools release manifests.
# Source commit: 36238355409c54c1b75b13a265516ef824c2c21c
pkgname=aros-tools-bin
pkgver=0.6.30
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.30/aros-tools-v0.6.30-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('e010d8cb97d7bfe59039a9b48c2a723183080a6ee5c6ccbca6dc45152d750aea')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.30/aros-tools-v0.6.30-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('ec9526e9a8fb27fb0b07e96fa039551bec4ca35799f15e384f77b01a99421455')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.30-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" "$root/THIRD-PARTY-NOTICES" -t "$pkgdir/usr/share/licenses/aros-tools"
}
