# Maintainer: Yasir Hassan <211019852+sirrryasir@users.noreply.github.com>
pkgname=whosgot-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='See what holds your local dev ports, and stop it safely'
arch=('x86_64' 'aarch64')
url='https://github.com/sirrryasir/whosgot'
license=('MIT')
provides=('whosgot')
conflicts=('whosgot')
source_x86_64=("$url/releases/download/v$pkgver/whosgot-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/whosgot-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('71c77b98b0f2a0d27f7d04c4a55fb73d94d780be158adc6b71e77ca160fc1088')
sha256sums_aarch64=('a47a3ba603b5e9ec8dd5f4752182522c610d51947d2b9fb69abc285f1142c856')

package() {
  cd "whosgot-$CARCH-unknown-linux-musl"
  install -Dm755 whosgot "$pkgdir/usr/bin/whosgot"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cd dist-extra
  install -Dm644 THIRD-PARTY-LICENSES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.txt"
  install -Dm644 whosgot.1 "$pkgdir/usr/share/man/man1/whosgot.1"
  install -Dm644 completions/whosgot.bash "$pkgdir/usr/share/bash-completion/completions/whosgot"
  install -Dm644 completions/_whosgot "$pkgdir/usr/share/zsh/site-functions/_whosgot"
  install -Dm644 completions/whosgot.fish "$pkgdir/usr/share/fish/vendor_completions.d/whosgot.fish"
}
