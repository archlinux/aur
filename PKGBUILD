# Maintainer: Jean-Pierre Bergamin <james@ractive.ch>
# Auto-updated by the release workflow in ractive/hoppy.
pkgname=hoppy-bin
_bin=hoppy
pkgver=0.11.0
pkgrel=1
pkgdesc="CLI for bunny.net cloud and edge services"
arch=('x86_64' 'aarch64')
url="https://github.com/ractive/hoppy"
license=('MIT')
provides=("$_bin")
conflicts=("$_bin")
source_x86_64=("https://github.com/ractive/hoppy/releases/download/v${pkgver}/hoppy-v0.11.0-x86_64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('ac6d06ca1d760f634c49dfac148a4a8532b69e33fb54824c42a323154349cc7f')
source_aarch64=("https://github.com/ractive/hoppy/releases/download/v${pkgver}/hoppy-v0.11.0-aarch64-unknown-linux-musl.tar.gz")
sha256sums_aarch64=('f549218ae13711689d5e52687e49d3739a339287c7929d8a1f6eabd43895931b')

package() {
  install -Dm755 "$_bin" "$pkgdir/usr/bin/$_bin"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
  if [ -f README.md ]; then
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  fi
  if [ -f "completions/$_bin.bash" ]; then
    install -Dm644 "completions/$_bin.bash" "$pkgdir/usr/share/bash-completion/completions/$_bin"
  fi
  if [ -f "completions/_$_bin" ]; then
    install -Dm644 "completions/_$_bin" "$pkgdir/usr/share/zsh/site-functions/_$_bin"
  fi
  if [ -f "completions/$_bin.fish" ]; then
    install -Dm644 "completions/$_bin.fish" "$pkgdir/usr/share/fish/vendor_completions.d/$_bin.fish"
  fi
  if compgen -G "man/*.1" > /dev/null; then
    for m in man/*.1; do
      install -Dm644 "$m" "$pkgdir/usr/share/man/man1/$(basename "$m")"
    done
  fi
}
