# Maintainer: Yasir Hassan <211019852+sirrryasir@users.noreply.github.com>
pkgname=whosgot-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='See what holds your local dev ports, and stop it safely'
arch=('x86_64' 'aarch64')
url='https://github.com/sirrryasir/whosgot'
license=('MIT')
provides=('whosgot')
conflicts=('whosgot')
source_x86_64=("$url/releases/download/v$pkgver/whosgot-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/whosgot-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('53a21100f41a13cb06353f242478b8cee5ae1d67a1bfb368fbbfe4f237876988')
sha256sums_aarch64=('e7e7f2c995b7db91403cd062ef76da1935056dfc2e5945ca6dd79d29032f8099')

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
