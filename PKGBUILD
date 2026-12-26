pkgname=tymaat-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Develops software with an AI agent from a hand-written, sectioned specification (binary package)"
arch=('x86_64' 'aarch64')
url="https://github.com/x71c9/tymaat"
license=('MIT')
depends=('glibc')
provides=('tymaat')
conflicts=('tymaat')

source_x86_64=("tymaat-x86_64-$pkgver.tar.gz::https://github.com/x71c9/tymaat/releases/download/v$pkgver/tymaat-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("tymaat-aarch64-$pkgver.tar.gz::https://github.com/x71c9/tymaat/releases/download/v$pkgver/tymaat-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=("739cfda1fbec5d471de53799128527ae092d90828594bc6e36c5c3a642de4598")
sha256sums_aarch64=("9113fee87253963bf3c5b4837a7ff4597654dafbc59e740a16001fc5bda787af")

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
