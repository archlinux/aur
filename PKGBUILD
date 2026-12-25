# Generated from verified aros-tools release manifests.
# Source commit: b32d337b3dd7fd95b5904cade840d5e8330c6a54
pkgname=aros-tools-bin
pkgver=0.6.26
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.26/aros-tools-v0.6.26-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('19781886e8774057e4e00b10b3b8c6fa00582d4712e85208a98fd07ad90f6ddb')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.26/aros-tools-v0.6.26-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('59c2bb991eba978849c0cd50cdb7fa18e7a5c384bd2010dac9f611ed3264921b')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.26-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
