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
pkgver=0.25.3
pkgrel=1
pkgdesc='Joy, product management that lives in your Git repository (CLI)'
arch=('x86_64' 'aarch64')
url='https://joyint.com/joy'
license=('MIT')
depends=('gcc-libs' 'glibc' 'zlib')
conflicts=('joy')
options=('!strip' '!debug')
source_x86_64=("joy-cli-x86_64-0.25.3.tar.xz::https://github.com/joyint/joy/releases/download/v0.25.3/joy-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("joy-cli-aarch64-0.25.3.tar.xz::https://github.com/joyint/joy/releases/download/v0.25.3/joy-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('5c6573c26f6e3d341d0fb28305b8596335521f3515859f15e2bb65e068aeced1')
sha256sums_aarch64=('338f3b7b60c52ecd99a69cc3b81815823b6568d6a2abeea6dfa28fd05df1450e')

package() {
  cd "joy-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 joy "$pkgdir/usr/bin/joy"
  install -Dm755 joy-forge "$pkgdir/usr/bin/joy-forge"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
