pkgname=pcw-cli-git
pkgver=0.1.1.r4.g2e4afbe
pkgrel=1
pkgdesc="Command-line client for ProxyCoreWrapper"
url='https://github.com/ProxyCoreWrapper/cli'
arch=('x86_64')
license=('MIT OR Apache-2.0')
options=('!debug')

depends=('glibc')
makedepends=('git' 'rust' 'protobuf')
provides=('pcw-cli')
conflicts=('pcw-cli')

source=("git+https://github.com/ProxyCoreWrapper/cli.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/cli"

  local version
  if version=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    printf '%s\n' "$version" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '0.0.0.r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd "$srcdir/cli"
  git submodule update --init --recursive
}

build() {
  cd "$srcdir/cli"
  cargo build --frozen --release
}

package() {
  cd "$srcdir/cli"

  install -Dm755 target/release/cli "$pkgdir/usr/bin/pcw-cli"
  install -Dm644 autocompletion/pcw-cli.bash \
    "$pkgdir/usr/share/bash-completion/completions/pcw-cli"
  install -Dm644 autocompletion/pcw-cli.fish \
    "$pkgdir/usr/share/fish/vendor_completions.d/pcw-cli.fish"
  install -Dm644 autocompletion/_pcw-cli \
    "$pkgdir/usr/share/zsh/site-functions/_pcw-cli"
  install -Dm644 LICENSE-MIT LICENSE-APACHE \
    -t "$pkgdir/usr/share/licenses/$pkgname/"
}
