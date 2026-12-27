# Maintainer: Undercat037 <deltacatdeveloper@gmail.com>
pkgname=ae-eselect
pkgver=1.5.0
pkgrel=1
pkgdesc="A modular configuration tool in the style of Gentoo eselect for aura-emerge: select profile, repositories and their keys, the world file, caches, the package database lock and Java environments - with Portage-like output."
arch=('x86_64')
url="https://undercat037.github.io/aura-emerge/"
# Github repo: https://github.com/Undercat037/ae-eselect
# Gitlab repo: https://gitlab.com/Undercat037/ae-eselect
license=('GPL-3.0-only')
depends=('gnupg' 'curl' 'pacman' 'aura-emerge')
makedepends=('rust' 'cargo')
conflicts=('portage' 'portage-git' 'eselect-git' 'ae-eselect-git')
provides=('eselect' 'ae-eselect')
install=ae-eselect.install
source=("$pkgname::git+https://github.com/Undercat037/ae-eselect.git#tag=v$pkgver")
sha256sums=('62b0c7e6dfaef8428c1aea91ab3f3866e8aee916a4da7d0989945df71c2e9bcc')

build() {
  cd "$srcdir/$pkgname" || return 1
  cargo build --release --locked

  # man pages (eselect.1, eselect-<module>.1, eselect-<module>-<action>.1)
  # and completions come straight from the clap definition
  local bin="$PWD/target/release/eselect"
  rm -rf man comp
  mkdir -p man comp
  "$bin" --gen-manpage man
  "$bin" --gen-completions bash >comp/bash
  "$bin" --gen-completions zsh >comp/zsh
  "$bin" --gen-completions fish >comp/fish
  local f
  for f in man/eselect.1 comp/bash comp/zsh comp/fish; do
    [[ -s $f ]] || {
      error "empty $f - refusing to package it"
      return 1
    }
  done
}

package() {
  cd "$srcdir/$pkgname" || return 1

  install -Dm755 target/release/eselect "$pkgdir/usr/bin/eselect"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.MD "$pkgdir/usr/share/doc/$pkgname/README.MD"
  install -Dm644 RU-README.MD "$pkgdir/usr/share/doc/$pkgname/RU-README.MD"
  install -Dm644 UA-README.MD "$pkgdir/usr/share/doc/$pkgname/UA-README.MD"

  install -Dm644 man/*.1 -t "$pkgdir/usr/share/man/man1/"

  install -Dm644 comp/bash "$pkgdir/usr/share/bash-completion/completions/eselect"
  install -Dm644 comp/zsh "$pkgdir/usr/share/zsh/site-functions/_eselect"
  install -Dm644 comp/fish "$pkgdir/usr/share/fish/vendor_completions.d/eselect.fish"

  # profile tree and repo templates/keys
  install -dm755 "$pkgdir/var/db/portage/profiles"
  install -dm755 "$pkgdir/var/db/portage/repos"
}
