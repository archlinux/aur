# Generated from verified aros-tools release manifests.
# Source commit: 8338d3a77a9eb5d701749821fc7f842597ceb3fe
pkgname=aros-tools-bin
pkgver=0.6.19
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.19/aros-tools-v0.6.19-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('e3c9761d648562b856767b17bd82b5ecc8f9c42152a6e9496b80c25be8f16d74')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.19/aros-tools-v0.6.19-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('14585a56bd4cfea3316e8ade53b12dd1179fa36bbc993200e0be0e3add9b649e')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.19-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
