# Maintainer: prietus <prietus@live.com>
pkgname=aurgus-bin
pkgver=0.3.2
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
sha256sums_x86_64=('76797de1e1c83a5f4b4c71c56bebcffd13005f859ef35ce847c39e4bfc42d671')
sha256sums_aarch64=('34c008da7669b3d5794d64cee3452b0a78f5761d0ff8fe81860c3e945dd69632')

package() {
  cd "$_name-$CARCH-linux"
  install -Dm755 aurgus "$pkgdir/usr/bin/aurgus"
  install -Dm644 completions/aurgus.bash "$pkgdir/usr/share/bash-completion/completions/aurgus"
  install -Dm644 completions/_aurgus "$pkgdir/usr/share/zsh/site-functions/_aurgus"
  install -Dm644 completions/aurgus.fish "$pkgdir/usr/share/fish/vendor_completions.d/aurgus.fish"
  install -Dm644 README.md "$pkgdir/usr/share/doc/aurgus/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/aurgus/LICENSE"
}
