pkgname=tymaat-bin
pkgver=0.3.2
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

sha256sums_x86_64=("c9015408029e435371fc785b8607c7f68d5119ec5dd497b4fc2ce49f9acba0f0")
sha256sums_aarch64=("7d0e45e01a19912d494ac16dd0491902d49102c0ab1bd8ac4f0fb37b4642fc38")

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
