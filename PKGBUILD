# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=cc-multitool-bin
_pkgname=cc-multitool
pkgver=0.1.0
pkgrel=1
pkgdesc='Installer for a way to use Claude Code: preferences, hooks, skills and settings from a menu (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/cc-multitool'
license=('GPL-3.0-or-later')
optdepends=(
  'claude-code: the program that is set up, if not installed another way'
  'github-cli: for the preferences about GitHub'
  'libnotify: messages for the phone on the desktop too'
  'tmux: for CC Manager'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# A static program, built and stripped by the upstream release workflow. Tags have no "v".
options=('!debug' '!strip')
source_x86_64=("$_pkgname-$pkgver-linux-x86_64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-arm64.tar.gz::$url/releases/download/$pkgver/$_pkgname-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('ac5a0856ec87d8af9b5544dc009c3cda40e9878fda33ab857e058246bdf7ecf8')
sha256sums_aarch64=('21aa4b541ed8d1da9506b43015d7aee0bde4d3cf6c3aca3aefc5af9efabf9063')

package() {
  cd "$_pkgname-$pkgver-linux-${CARCH/aarch64/arm64}"
  install -d "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
