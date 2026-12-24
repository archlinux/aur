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
pkgver=0.9.2
pkgrel=1
pkgdesc='Jyn, a personal task manager: plain YAML files, CLI-first'
arch=('x86_64' 'aarch64')
url='https://joyint.com/jyn'
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=('jyn')
conflicts=('jyn')
options=('!strip' '!debug')
source_x86_64=("jyn-cli-x86_64-0.9.2.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.2/jyn-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("jyn-cli-aarch64-0.9.2.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.2/jyn-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('85e93f33680384ceba56ee8acac94e6ae578439487c16fd348fb661d43ff05e7')
sha256sums_aarch64=('69ce9c0771998bdcd4591c9aef200b3dadbb392f4f3470884835b97301ec2176')

package() {
  cd "jyn-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 jyn "$pkgdir/usr/bin/jyn"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
