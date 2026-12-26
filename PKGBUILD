# Maintainer: prietus <prietus@live.com>
pkgname=aurgus-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="AUR helper that audits PKGBUILDs before building them (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/prietus/aurgus"
license=('GPL-3.0-or-later')
depends=('pacman' 'git' 'coreutils')
optdepends=('sudo: privilege elevation'
            'doas: privilege elevation'
            'gnupg: import PGP keys needed to verify sources')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
_name="${pkgname%-bin}-$pkgver"
source_x86_64=("$url/releases/download/v$pkgver/$_name-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_name-aarch64-linux.tar.gz")
sha256sums_x86_64=('891e83b1637f8477d159d8aa546218cfe3be72a0672ce7e12531e7a5d7bb203f')
sha256sums_aarch64=('acc8e971b8512aa8e4dfee3182d8bebb56ea62179b9f57d5b448b8837648017c')

package() {
  cd "$_name-$CARCH-linux"
  install -Dm755 aurgus "$pkgdir/usr/bin/aurgus"
  install -Dm644 completions/aurgus.bash "$pkgdir/usr/share/bash-completion/completions/aurgus"
  install -Dm644 completions/_aurgus "$pkgdir/usr/share/zsh/site-functions/_aurgus"
  install -Dm644 completions/aurgus.fish "$pkgdir/usr/share/fish/vendor_completions.d/aurgus.fish"
  install -Dm644 README.md "$pkgdir/usr/share/doc/aurgus/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/aurgus/LICENSE"
}
