# Generated from verified aros-tools release manifests.
# Source commit: 26711379a14a166373050beb03eef441294f5a36
pkgname=aros-tools-bin
pkgver=0.6.21
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.21/aros-tools-v0.6.21-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('3b176f4dd0c4ee9a2d12155f53eaae3d2a09fadb44a86b4d9816fbbeb6f5fbf9')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.21/aros-tools-v0.6.21-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('94100bc00dd154e2b683db22d5e44ff65305402c42c21160ba205430d2cb3982')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.21-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
