# Maintainer: Rayla (trail-b1az3r) <https://github.com/trail-b1az3r>
pkgname=spire-shell-git
_pkgname=spire-shell
pkgver=0.2.4.r109.ge5d7ea4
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
# SPIRE_VERSION=0.1.12 makepkg -si builds that version (0.1.10 or newer)
# with the Zsharpend it was made with; `spire update -D 0.1.12` does this
_tag=${SPIRE_VERSION:+#tag=v${SPIRE_VERSION#v}}
source=("$_pkgname::git+https://github.com/trail-b1az3r/spire-shell.git$_tag"
        "z-nd::git+https://github.com/trail-b1az3r/z-nd.git")
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(tr -d '[:space:]' < VERSION)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  if [[ -n ${SPIRE_VERSION:-} ]]; then
    # the Zsharpend of that Spire's day
    local when zc
    when=$(git -C "$_pkgname" log -1 --format=%cI)
    zc=$(git -C z-nd rev-list -1 --before="$when" HEAD)
    git -C z-nd checkout -q "$zc"
  fi
  cd z-nd
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR="$srcdir/z-nd/target"
  cd "$srcdir/z-nd"
  cargo build --frozen --release -p whetstone
  # versions before 0.2.0 run as a bundle and don't need wpp
  cargo build --frozen --release -p wpp 2>/dev/null || true
  cd "$srcdir/$_pkgname"
  WHETSTONE="$CARGO_TARGET_DIR/release/whetstone" WPP="$CARGO_TARGET_DIR/release/wpp" \
    sh ./compile-spire.sh
  if [[ ! -x build/spire.zzz ]]; then
    printf '%s\n' '#!/bin/sh' \
      'exec /usr/lib/spire-shell/bin/whetstone run /usr/lib/spire-shell/build/spire.wsb -- "$@"' \
      > build/spire.zzz
    chmod 755 build/spire.zzz
  fi
}

check() {
  cd "$srcdir/$_pkgname"
  if [[ -f build/spire.wsb && $(head -c2 build/spire.zzz) == '#!' ]]; then
    "$srcdir/z-nd/target/release/whetstone" run build/spire.wsb -- -c 'echo (math 6 \* 7)' | grep -qx 42
  else
    ./build/spire.zzz -c 'echo (math 6 \* 7)' | grep -qx 42
  fi
}

package() {
  cd "$_pkgname"
  local lib="$pkgdir/usr/lib/$_pkgname"
  install -Dm755 build/spire.zzz "$lib/build/spire.zzz"
  if [[ $(head -c2 build/spire.zzz) == '#!' ]]; then
    install -Dm644 build/spire.wsb "$lib/build/spire.wsb"
    install -Dm755 "$srcdir/z-nd/target/release/whetstone" "$lib/bin/whetstone"
  fi
  install -Dm644 VERSION README.md -t "$lib"
  cp -r docs assets "$lib/"
  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/build/spire.zzz" "$pkgdir/usr/bin/spire"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 docs/spire.md "$pkgdir/usr/share/doc/$_pkgname/spire.md"
}
