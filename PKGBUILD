# Generated from verified aros-tools release manifests.
# Source commit: 38ad2b7271b60fb8f512c557e255c709c0343a5c
pkgname=aros-tools-bin
pkgver=0.6.25
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.25/aros-tools-v0.6.25-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('1b1f36acb700ea1d286b357763cb1f046a602f8840e5553cabd6f72edbde22e6')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.25/aros-tools-v0.6.25-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('617f50b5c8f55fbba91be754884998cfbc1542d41d3ea2443f3fb9723ca713b2')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.25-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
