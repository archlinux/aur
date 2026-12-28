# Generated from verified aros-tools release manifests.
# Source commit: d546816a6a2aa479a0827208203338bd3b27c707
pkgname=aros-tools-bin
pkgver=0.6.28
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.28/aros-tools-v0.6.28-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('e881aefbc659d1f7820e7b07a969571e32dc4dd61cc6f9a5a9d7ff9336d127c1')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.28/aros-tools-v0.6.28-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('f6c6a835fc8f4faf647e86a0b0f8792c9edc107a15b9f787fd8c5b7707edbda4')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.28-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
