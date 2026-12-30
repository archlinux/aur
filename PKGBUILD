# Generated from verified aros-tools release manifests.
# Source commit: 5c31aef3e40601a45629185ccd13a5cd1521d7cf
pkgname=aros-tools-bin
pkgver=0.6.29
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.29/aros-tools-v0.6.29-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('763f050499d013f4980896758a0600d908ac55f0a3b899fc113927e5ce7f1d05')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.29/aros-tools-v0.6.29-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('5a336d2ec4d0a92eb28d443fe1661d83f3b35873e7c99e954a71dbfc296f457f')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.29-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" "$root/THIRD-PARTY-NOTICES" -t "$pkgdir/usr/share/licenses/aros-tools"
}
