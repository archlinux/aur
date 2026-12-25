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
pkgver=0.9.3
pkgrel=1
pkgdesc='Jyn, a personal task manager: plain YAML files, CLI-first'
arch=('x86_64' 'aarch64')
url='https://joyint.com/jyn'
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=('jyn')
conflicts=('jyn')
options=('!strip' '!debug')
source_x86_64=("jyn-cli-x86_64-0.9.3.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.3/jyn-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("jyn-cli-aarch64-0.9.3.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.3/jyn-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('dafa87d9621c3f3662415bbbab1367b03fd65bf6c49d0c6afe0f2b8050ba9779')
sha256sums_aarch64=('7be23fe01a00aa120652462c20218b3ed2cb93ef2416b68341f98af22102a548')

package() {
  cd "jyn-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 jyn "$pkgdir/usr/bin/jyn"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
