# Generated from verified aros-tools release manifests.
# Source commit: 108e4b6250bb95aeb4373f61bba5fc508d8a1054
pkgname=aros-tools-bin
pkgver=0.6.22
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.22/aros-tools-v0.6.22-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('a9b5bb4f665905a72977ed6cd76fac1f8ccd5315240916945e0de39ff5cc5360')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.22/aros-tools-v0.6.22-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('6fe55b65bb2e15fc68a926e5c621d9b372ff0660a80fef14ec8bba88ac1782be')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.22-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
