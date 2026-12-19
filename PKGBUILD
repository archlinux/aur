# Maintainer: Rayla (trail-b1az3r) <https://github.com/trail-b1az3r>
pkgname=zsharpend
pkgver=0.1.1
pkgrel=1
_commit=4e09747a6390abd0bca53c014b9e47bcc30f6b76
pkgdesc="Zsharpend, a programming language: the whetstone compiler, the wpp native compiler, the zap package tool and zspp"
arch=('x86_64' 'aarch64')
url="https://github.com/trail-b1az3r/z-nd"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
provides=('whetstone' 'wpp')
source=("$pkgname-$pkgver.tar.gz::https://github.com/trail-b1az3r/z-nd/archive/$_commit.tar.gz")
sha256sums=('ff060e7c60d2a63cfc78b1fd68f823c22bd5b5ea3ff09376b006762ce5769c7d')
# wpp turns a copy of itself into native programs; keep the binaries as cargo built them
options=('!strip' '!debug' '!lto')

prepare() {
  cd "z-nd-$_commit"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "z-nd-$_commit"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p whetstone -p wpp -p zap -p zsharpend
}

check() {
  cd "z-nd-$_commit"
  ./target/release/whetstone --version | grep -q "$pkgver"
  ./target/release/wpp --help >/dev/null
}

package() {
  cd "z-nd-$_commit"
  install -Dm755 target/release/{whetstone,wpp,zap,zspp} -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md docs/*.md docs/stdlib-api.txt -t "$pkgdir/usr/share/doc/$pkgname"
  cp -r examples "$pkgdir/usr/share/doc/$pkgname/"
}
