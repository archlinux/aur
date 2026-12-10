# Maintainer: Sebastian Korotkiewicz <skorotkiewicz@gmail.com>
pkgname=zar
pkgver=0.21.0
pkgrel=1
pkgdesc='Modern archive format with fast parallel compression, history, and FUSE mounting (prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/brmmm3/zar-rs'
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxcb')
makedepends=('help2man')
options=(!strip !debug)
install=zar.install

_tag="$pkgver"
_release="$url/releases/download/$_tag"
source=("zar-LICENSE-APACHE-$pkgver::https://raw.githubusercontent.com/brmmm3/zar-rs/master/LICENSE-APACHE"
        "zar-LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/brmmm3/zar-rs/master/LICENSE-MIT"
        "zar.1"
        "zar")
source_x86_64=("zar-rs-$pkgver-x86_64.tar.gz::$_release/zar-rs-linux-x86_64.tar.gz")
source_aarch64=("zar-rs-$pkgver-aarch64.tar.gz::$_release/zar-rs-linux-aarch64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
            'aa1b8e2f356b68e07ff390cdfc9c7312c9d5490070b38e186a4458726a4b2a50'
            '222d1a7c419648cbebefee75e014a8aabd59bad0247aaf57709c26a59c03d4eb'
            'ea579db8501a470e260dad5af286bb941d3d83d5ed69be12bfe73727398ac4e6')
sha256sums_x86_64=('dc3f3f1faa4cd8b3e391203d527e4ce4c109cece10d02304f5ff9303ab4706de')
sha256sums_aarch64=('b57ff6831b4ff598edea9b002032603ba531bc471eade429d0507d91aa0acc2d')

package() {
  cd "$srcdir/zar-rs-linux-$CARCH"

  local binaries=(zarc zarg zarmount zarmcp zcopy)
  for bin in "${binaries[@]}"; do
    install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    help2man -N --no-discard-stderr --version-string="$pkgver" -n "ZAR archive tool" -o "$bin.1" ./$bin
    install -Dm644 "$bin.1" "$pkgdir/usr/share/man/man1/$bin.1"
  done

  # Install zar dispatcher
  install -Dm755 "$srcdir/zar" "$pkgdir/usr/bin/zar"

  # Install main zar man page with quick start
  install -Dm644 "$srcdir/zar.1" "$pkgdir/usr/share/man/man1/zar.1"

  install -Dm644 "$srcdir/zar-LICENSE-APACHE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 "$srcdir/zar-LICENSE-MIT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
