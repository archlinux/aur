# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=elan-lean-bin
pkgver=4.5.0
pkgrel=1
pkgdesc="Lean version manager"
arch=('aarch64' 'x86_64')
url="https://github.com/leanprover/elan"
license=('Apache-2.0' 'MIT')
provides=("elan-lean=$pkgver")
conflicts=('elan-lean')
source=("https://raw.githubusercontent.com/leanprover/elan/refs/heads/master"/LICENSE-{APACHE,MIT})
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://github.com/leanprover/elan/releases/download/v$pkgver/elan-aarch64-unknown-linux-gnu.tar.gz")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://github.com/leanprover/elan/releases/download/v$pkgver/elan-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('SKIP'
            'SKIP')
sha256sums_aarch64=('bcbd317af7c5b6a14c55cbaa601045f4bd2513ec36ae38cc0764bd894e270695')
sha256sums_x86_64=('797beeb1244d07a6887942f85b32b5c03339c5a69adbb24ffa6ca747eb6bd5e4')


package() {
  install -Dm755 "$srcdir/elan-init" "$pkgdir/usr/bin/elan"

  _binlinks=('lake' 'lean' 'leanchecker' 'leanpkg')
  for link in "${_binlinks[@]}"; do
    ln -s /usr/bin/elan "$pkgdir/usr/bin/${link}"
  done

  install -d \
    "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/fish/vendor_completions.d" \
    "$pkgdir/usr/share/zsh/site-functions"
  "$pkgdir/usr/bin/elan" completions bash > "$pkgdir/usr/share/bash-completion/completions/elan"
  "$pkgdir/usr/bin/elan" completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/elan.fish"
  "$pkgdir/usr/bin/elan" completions zsh > "$pkgdir/usr/share/zsh/site-functions/_elan"

  install -Dm644 LICENSE-{APACHE,MIT} -t "$pkgdir/usr/share/licenses/elan-lean"
}
