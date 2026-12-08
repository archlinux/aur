# Generated from verified aros-tools release manifests.
# Source commit: 8b18701dceaa3eb84f6a0e025af20480f6d13302
pkgname=aros-tools-bin
pkgver=0.6.18
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.18/aros-tools-v0.6.18-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('97361e4ac716087526473e85740449179756413606bb70e64afe9e2dd21cd2a1')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.18/aros-tools-v0.6.18-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('ef35e64189ba60c6593a2725ce8d64893e8b013cc2ff8bbe178f18b8bce49ad4')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.18-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
