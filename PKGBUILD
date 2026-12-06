# Maintainer: Andreas Baumann <mail@andreasbaumann.cc>
# Contributor: Daurnimator <daurnimator@archlinux.org>
# Contributor: Justin Kromlinger <hashworks@archlinux.org>
# Contributor: Wesley Moore <wes@wezm.net>
pkgname=mdcat
pkgver=2.20.2
pkgrel=2
pkgdesc='Sophisticated Markdown rendering for the terminal'
arch=('i686' 'x86_64')
url="https://github.com/BIRSAx2/mdcat"
license=('MPL-2.0')
options=(!lto)
depends=('gcc-libs' 'openssl' 'curl')
makedepends=('asciidoctor'
             'cargo')
checkdepends=('less' 'fzf')
optdepends=('less: for mdless'
            'fzf: for mdpick')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$pkgname-$pkgver.tar.gz")
sha256sums=('511a20572635faa0d6b0fd1080d7336a5b38738ad6d189abe9c7a71facd3c5d7')

prepare() {
  cd "${pkgname}-${pkgname}-${pkgver}"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "${pkgname}-${pkgname}-${pkgver}"
  cargo build --frozen --release --target-dir=target
  asciidoctor -b manpage -a reproducible -o mdcat.1 mdcat.1.adoc
}

check() {
  cd "${pkgname}-${pkgname}-${pkgver}"
  cargo test --frozen
}

package() {
  cd "${pkgname}-${pkgname}-${pkgver}"

  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  # Link binary as mdless. When invoked as mdless mdcat will paginate
  # output by default.
  ln -sf mdcat "$pkgdir/usr/bin/mdless"
  # Link binary as mdpick. When invoked as mdpick mdcat fuzzy-finds a markdown
  # file with fzf, then renders it as mdless would.
  ln -sf mdcat "$pkgdir/usr/bin/mdpick"

  mkdir -p "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions/" \
    "$pkgdir/usr/share/fish/vendor_completions.d/"
  for binary in mdcat mdless mdpick; do
    "$pkgdir/usr/bin/$binary" --completions bash > "$pkgdir/usr/share/bash-completion/completions/$binary"
    "$pkgdir/usr/bin/$binary" --completions zsh > "$pkgdir/usr/share/zsh/site-functions/_$binary"
    "$pkgdir/usr/bin/$binary" --completions fish > "$pkgdir/usr/share/fish/vendor_completions.d/$binary.fish"
  done

  gzip -n mdcat.1
  install -Dm644 mdcat.1.gz "$pkgdir/usr/share/man/man1/mdcat.1.gz"
  ln -sf mdcat.1.gz "$pkgdir/usr/share/man/man1/mdless.1.gz"
  ln -sf mdcat.1.gz "$pkgdir/usr/share/man/man1/mdpick.1.gz"
}
