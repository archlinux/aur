# Maintainer: Javad Rajabzadeh <ja7ad@live.com>

pkgname=hydra-cli-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Transfer files over many connections and mirrors at once (precompiled static binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/Sensifai-BV/hydra"
license=('GPL-3.0-or-later')
provides=('hydra-cli')
conflicts=('hydra' 'hydra-cli' 'hydra-download-manager' 'hydra-download-manager-bin')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/hydra-cli-$pkgver-linux-amd64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/hydra-cli-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('SKIP')
sha256sums_aarch64=('SKIP')

package() {
  local _arch _name
  case "$CARCH" in
    x86_64) _arch="amd64" ;;
    aarch64) _arch="arm64" ;;
  esac
  cd "$srcdir/hydra-cli-$pkgver-linux-$_arch"

  install -Dm755 hydra "$pkgdir/usr/bin/hydra"
  # The short second name: this package already conflicts with THC-Hydra.
  ln -sf hydra "$pkgdir/usr/bin/hya"

  install -Dm644 -t "$pkgdir/usr/share/man/man1" man/*.1
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE LICENSING.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md THIRD-PARTY-NOTICES.md

  install -d "$pkgdir"/usr/share/{bash-completion/completions,zsh/site-functions,fish/vendor_completions.d}
  for _name in hydra hya; do
    ./hydra completions bash --bin-name "$_name" > "$pkgdir/usr/share/bash-completion/completions/$_name"
    ./hydra completions zsh --bin-name "$_name" > "$pkgdir/usr/share/zsh/site-functions/_$_name"
    ./hydra completions fish --bin-name "$_name" > "$pkgdir/usr/share/fish/vendor_completions.d/$_name.fish"
  done
}
