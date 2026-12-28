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
pkgver=0.9.4
pkgrel=1
pkgdesc='Jyn, a personal task manager: plain YAML files, CLI-first'
arch=('x86_64' 'aarch64')
url='https://joyint.com/jyn'
license=('MIT')
depends=('gcc-libs' 'glibc')
provides=('jyn')
conflicts=('jyn')
options=('!strip' '!debug')
source_x86_64=("jyn-cli-x86_64-0.9.4.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.4/jyn-cli-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("jyn-cli-aarch64-0.9.4.tar.xz::https://github.com/joyint/jyn/releases/download/v0.9.4/jyn-cli-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('eeba377f46b7913b7f38f0192e238ca28150644ce42e69b86b339ba13e4aa59d')
sha256sums_aarch64=('89831bee12a6c1ec5aee5269116c110e079f9c9b517672e31ff3c2fcc7fe2eae')

package() {
  cd "jyn-cli-${CARCH}-unknown-linux-gnu"
  install -Dm755 jyn "$pkgdir/usr/bin/jyn"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
