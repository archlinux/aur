pkgname=tymaat-bin
pkgver=0.3.3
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

sha256sums_x86_64=("5099e7d59e40c4abab60d406146862876554cfff68e462621deba099aec00a5e")
sha256sums_aarch64=("347443d87e8de53509a109e6b28477cd05306d63bee14b10aa4644e7a82d9739")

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
