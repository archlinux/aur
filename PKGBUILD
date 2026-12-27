# Maintainer: Joydev GmbH (https://joydev.com)
#
# Template, not a finished PKGBUILD: `just publish-aur <version>` fills the
# @...@ fields from the published release, test-builds it and pushes the
# result with its .SRCINFO.
#
# Repacks the release archive joy-cli-<target>.tar.xz: joy and the forge
# connector joy-forge beside it. The -bin suffix is the AUR
# rule for prebuilt binaries. The AUR package `joy`, a programming language,
# installs a /usr/bin/joy of its own: the two conflict, and this package
# does not claim to provide `joy`.

pkgname=joyint-joy-bin
pkgver=0.25.6
pkgrel=1
pkgdesc='Joy, product management that lives in your Git repository (CLI)'
arch=('x86_64' 'aarch64')
url='https://joyint.com/joy'
license=('MIT')
depends=('gcc-libs' 'glibc' 'zlib')
conflicts=('joy')
options=('!strip' '!debug')
source_x86_64=("joy-cli-x86_64-0.25.6.tar.xz::https://github.com/joyint/joy/releases/download/v0.25.6/joy-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("joy-cli-aarch64-0.25.6.tar.xz::https://github.com/joyint/joy/releases/download/v0.25.6/joy-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('8e41d60d10cd9ddbc41930613ca64a304042c48c6f3f304a3f7ebabb249d0eb9')
sha256sums_aarch64=('f1196155646acd38033009befa47aa70f990f9a2ed184413672a170d0e9fe6e4')

package() {
  cd "joy-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 joy "$pkgdir/usr/bin/joy"
  install -Dm755 joy-forge "$pkgdir/usr/bin/joy-forge"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
