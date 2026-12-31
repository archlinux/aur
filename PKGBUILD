# Maintainer: Joydev GmbH (https://joydev.com)
#
# Template, not a finished PKGBUILD: `just publish-aur <version>` fills the
# @...@ fields from the published release, test-builds it and pushes the
# result with its .SRCINFO.
#
# Repacks the release archive jyn-cli-<target>.tar.xz: the jyn binary.
# The -bin suffix is the AUR
# rule for prebuilt binaries; provides makes `yay -S jyn` find it while no
# package of that name exists.

pkgname=joyint-jyn-bin
pkgver=0.9.5
pkgrel=1
pkgdesc='Jyn, a personal task manager: plain YAML files, CLI-first'
arch=('x86_64' 'aarch64')
url='https://joyint.com/jyn'
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=('jyn')
conflicts=('jyn')
options=('!strip' '!debug')
source_x86_64=("jyn-cli-x86_64-0.9.5.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.5/jyn-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("jyn-cli-aarch64-0.9.5.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.5/jyn-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('ac8bbb9c570f5b2040bbffc4e3bbde8842673dda5658ad1ebcc4c38b43023590')
sha256sums_aarch64=('1de14888fc1d6ba67828612ec1889920ac64fceee883875b7c726818f5662471')

package() {
  cd "jyn-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 jyn "$pkgdir/usr/bin/jyn"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
