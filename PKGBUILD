# Maintainer: Rayla (trail-b1az3r) <https://github.com/trail-b1az3r>
pkgname=spire-shell-git
_pkgname=spire-shell
pkgver=0.2.2.r104.ga32875e
pkgrel=1
pkgdesc="Spire, a fish-style shell with bash and zsh syntax, written in Zsharpend and built to a native executable"
arch=('x86_64' 'aarch64')
url="https://github.com/trail-b1az3r/spire-shell"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('git' 'cargo')
optdepends=('curl: disnews, spire-zsh-plug and update checks'
            'wget: used when curl is missing'
            'xdg-utils: disnews -o opens news in your browser'
            'git: installing zsh plugins with spire-zsh-plug')
provides=('spire-shell' 'spire')
conflicts=('spire-shell')
install=spire-shell.install
# the Spire program is appended to the executable, so stripping would cut it off
options=('!strip' '!debug' '!lto')
source=("$_pkgname::git+https://github.com/trail-b1az3r/spire-shell.git"
        "z-nd::git+https://github.com/trail-b1az3r/z-nd.git")
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(tr -d '[:space:]' < VERSION)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd z-nd
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR="$srcdir/z-nd/target"
  cd "$srcdir/z-nd"
  cargo build --frozen --release -p whetstone -p wpp
  cd "$srcdir/$_pkgname"
  WHETSTONE="$CARGO_TARGET_DIR/release/whetstone" WPP="$CARGO_TARGET_DIR/release/wpp" \
    sh ./compile-spire.sh
}

check() {
  cd "$srcdir/$_pkgname"
  ./build/spire.zzz -c 'echo (math 6 \* 7)' | grep -qx 42
}

package() {
  cd "$_pkgname"
  local lib="$pkgdir/usr/lib/$_pkgname"
  install -Dm755 build/spire.zzz "$lib/build/spire.zzz"
  install -Dm644 VERSION README.md -t "$lib"
  cp -r docs assets "$lib/"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/build/spire.zzz" "$pkgdir/usr/bin/spire"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/spire.md "$pkgdir/usr/share/doc/$_pkgname/spire.md"
}
