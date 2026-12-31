pkgname=tymaat-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Develops software with an AI agent from a human-written, sectioned specification (binary package)"
arch=('x86_64' 'aarch64')
url="https://github.com/x71c9/tymaat"
license=('MIT')
depends=('glibc')
provides=('tymaat')
conflicts=('tymaat')

source_x86_64=("tymaat-x86_64-$pkgver.tar.gz::https://github.com/x71c9/tymaat/releases/download/v$pkgver/tymaat-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("tymaat-aarch64-$pkgver.tar.gz::https://github.com/x71c9/tymaat/releases/download/v$pkgver/tymaat-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=("8f78bde0c412f141fc136378cf9b27d5dfcef96022b5602acc029c8c11d6a6cb")
sha256sums_aarch64=("ed27187776bc5373a82f83766a1e90fb360ed8ae8dbc9ad18c70b215f65d4962")

package() {
  if [[ $CARCH == "x86_64" ]]; then
    tar -xzf "tymaat-x86_64-$pkgver.tar.gz"
  elif [[ $CARCH == "aarch64" ]]; then
    tar -xzf "tymaat-aarch64-$pkgver.tar.gz"
  fi
  install -Dm755 "tymaat" "$pkgdir/usr/bin/tymaat"
  "./tymaat" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/tymaat"
  "./tymaat" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_tymaat"
  "./tymaat" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/tymaat.fish"
  "./tymaat" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/tym"
  "./tymaat" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_tym"
  "./tymaat" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/tym.fish"
  ln -s tymaat "$pkgdir/usr/bin/tym"
}
