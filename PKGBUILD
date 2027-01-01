# Maintainer: prietus <prietus@live.com>
pkgname=aurgus-bin
pkgver=0.3.3
pkgrel=1
pkgdesc="AUR helper that audits PKGBUILDs before building them (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/prietus/aurgus"
license=('GPL-3.0-or-later')
depends=('pacman' 'git' 'coreutils')
optdepends=('sudo: privilege elevation'
            'doas: privilege elevation'
            'gnupg: import PGP keys needed to verify sources'
            'bubblewrap: build packages in a sandbox')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
_name="${pkgname%-bin}-$pkgver"
source_x86_64=("$url/releases/download/v$pkgver/$_name-x86_64-linux.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/$_name-aarch64-linux.tar.gz")
sha256sums_x86_64=('eb7993a606ceeb93bb3ef9210dc473dbd7104b92a1e69176b6d7228808d3d349')
sha256sums_aarch64=('aad3652ee998000ec8476ee6dc57cf84c6429e3f3596c14220ff19f5c8fd49f0')

package() {
  cd "$_name-$CARCH-linux"
  install -Dm755 aurgus "$pkgdir/usr/bin/aurgus"
  install -Dm644 completions/aurgus.bash "$pkgdir/usr/share/bash-completion/completions/aurgus"
  install -Dm644 completions/_aurgus "$pkgdir/usr/share/zsh/site-functions/_aurgus"
  install -Dm644 completions/aurgus.fish "$pkgdir/usr/share/fish/vendor_completions.d/aurgus.fish"
  install -Dm644 README.md "$pkgdir/usr/share/doc/aurgus/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/aurgus/LICENSE"
}
