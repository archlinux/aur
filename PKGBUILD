pkgname=tymaat-bin
pkgver=0.3.1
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

sha256sums_x86_64=("1df45f18670d7c8456315644e9ad48ba616566fa20fc4d93444256902dc1d438")
sha256sums_aarch64=("3f6dbe24cf421c8654127cb81a6093745cb2025145d69532b5accaa250930ebd")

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
