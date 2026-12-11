# Generated from verified aros-tools release manifests.
# Source commit: 668282eb1de0831b08e1b69eb1a974da502d1368
pkgname=aros-tools-bin
pkgver=0.6.20
pkgrel=1
pkgdesc='Reproducible host-side build and development tools for AROS'
arch=('x86_64' 'aarch64')
url='https://github.com/metaneutrons/aros-tools'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'ca-certificates' 'cmake' 'curl' 'git' 'ninja' 'patch' 'python')
provides=('aros-tools')
conflicts=('aros-tools')
options=('!strip')
source_x86_64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.20/aros-tools-v0.6.20-x86_64-unknown-linux-gnu.tar.gz')
sha256sums_x86_64=('91f162529597d44e9832622dfcfacbd8f2f30acfe93ee49e46ce2e7453a9c4b6')
source_aarch64=('https://github.com/metaneutrons/aros-tools/releases/download/v0.6.20/aros-tools-v0.6.20-aarch64-unknown-linux-gnu.tar.gz')
sha256sums_aarch64=('5df9c27f55caf45fad462458358b4653167a356e63815038784f711a10d6d023')

package() {
  local target
  case "$CARCH" in
    x86_64) target='x86_64-unknown-linux-gnu' ;;
    aarch64) target='aarch64-unknown-linux-gnu' ;;
    *) return 1 ;;
  esac
  local root="$srcdir/aros-tools-v0.6.20-$target"
  install -Dm755 "$root"/bin/* -t "$pkgdir/usr/bin"
  install -Dm644 "$root/README.md" -t "$pkgdir/usr/share/doc/aros-tools"
  install -Dm644 "$root/LICENSE" -t "$pkgdir/usr/share/licenses/aros-tools"
}
