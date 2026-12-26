# Maintainer: Undercat037 <deltacatdeveloper@gmail.com>
pkgname=aura-emerge
pkgver=3.1.0
pkgrel=1
pkgdesc="A standalone Gentoo-style emerge for Arch Linux - installs from official repos, the AUR, and ABS, scans PKGBUILDs for supply-chain red flags before building, and runs untrusted build steps inside a bwrap sandbox. (git version)"
arch=('x86_64')
url="https://undercat037.github.io/aura-emerge/"
# Github repo: https://github.com/Undercat037/aura-emerge
# Gitlab repo: https://gitlab.com/Undercat037/aura-emerge
license=('GPL-3.0-only')
depends=('git' 'sudo' 'bubblewrap' 'pacman' 'gnupg' 'libalpm.so')
optdepends=('devtools: for --abs support (pkgctl repo clone)'
  'ae-eselect: full eselect multitool (profile, repository, world, cache, db) instead of the profile-only shim')
makedepends=('rust' 'cargo')
options=('!lto')
conflicts=('portage' 'portage-git' 'eselect-git' 'aura-emerge-git')
provides=('emerge' 'portageq' 'eselect' 'aura-emerge')
install=aura-emerge.install
backup=('etc/portage/world' 'etc/portage/ae-repos.conf' 'etc/portage/repos.conf/99example.conf'
  'var/db/portage/profiles/1.0/custom/base/parent'
  'var/db/portage/profiles/1.0/custom/base/packages'
  'var/db/portage/profiles/1.0/custom/base/make.defaults'
  'var/db/portage/profiles/1.0/custom/base/services')
source=("$pkgname::git+https://github.com/Undercat037/aura-emerge.git#tag=v$pkgver")
sha256sums=('4a287e1e1bd065f88acc84289c4c39b5aa8ff415f2c14a18427e9000f9345070')

build() {
  cd "$srcdir/$pkgname" || return 1
  cargo build --release --locked

  local bin="$PWD/target/release/aura-emerge"
  "$bin" --gen-manpage >man.1
  "$bin" --gen-completions bash >comp.bash
  "$bin" --gen-completions zsh >comp.zsh
  "$bin" --gen-completions fish >comp.fish
  for f in man.1 comp.bash comp.zsh comp.fish; do
    [[ -s $f ]] || {
      error "empty $f - refusing to package it"
      return 1
    }
  done
}

package() {
  cd "$srcdir/$pkgname" || return 1

  install -Dm755 target/release/aura-emerge "$pkgdir/usr/bin/emerge"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # docs + example configs
  install -Dm644 README.MD "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 RU-README.MD "$pkgdir/usr/share/doc/$pkgname/RU-README.md"
  install -Dm644 UA-README.MD "$pkgdir/usr/share/doc/$pkgname/UA-README.md"
  install -Dm644 misc/make.conf "$pkgdir/usr/share/doc/$pkgname/examples/make.conf"
  install -Dm644 misc/makepkg.conf "$pkgdir/usr/share/doc/$pkgname/examples/makepkg.conf"
  install -Dm644 misc/package.mask "$pkgdir/usr/share/doc/$pkgname/examples/package.mask"
  install -Dm644 misc/repos.conf "$pkgdir/usr/share/doc/$pkgname/examples/repos.conf"

  # local repos (FEATURES="localrepo")
  install -Dm644 misc/ae-repos.conf "$pkgdir/etc/portage/ae-repos.conf"
  # repos.conf (FEATURES="repos")
  install -Dm644 misc/repos.conf "$pkgdir/etc/portage/repos.conf/99example.conf"

  # install manpage
  install -Dm644 man.1 "$pkgdir/usr/share/man/man1/emerge.1"

  # /etc/portage: world is tracked, sets/ and hooks/ are user dirs
  install -dm755 "$pkgdir/etc/portage/sets"
  install -dm755 "$pkgdir/etc/portage/hooks"
  install -Dm644 /dev/null "$pkgdir/etc/portage/world"

  # shell completions
  install -Dm644 comp.bash "$pkgdir/usr/share/bash-completion/completions/emerge"
  install -Dm644 comp.zsh "$pkgdir/usr/share/zsh/site-functions/_emerge"
  install -Dm644 comp.fish "$pkgdir/usr/share/fish/vendor_completions.d/emerge.fish"

  # profile tree (1.0/<init>/{base,desktop,server}, layers/de + layers/gpu
  # components, custom/ user zone) for --list-profiles / --set-profile /
  # eselect profile set, incl. the init migration data (init.packages,
  # services, make.defaults INIT=, repos + provision)
  if [[ -d profiles/1.0 ]]; then
    install -dm755 "$pkgdir/var/db/portage/profiles"
    cp -r profiles/1.0 "$pkgdir/var/db/portage/profiles/"
    install -Dm644 profiles/README.md "$pkgdir/usr/share/doc/$pkgname/profiles-README.md"
  fi

  # eselect shim (profile module only). post_install links it into
  # /usr/local only when no real eselect (aura-emerge-eselect) is installed, so
  # nothing here can conflict with ae-eselect's files.
  install -Dm755 misc/eselect-shim.sh "$pkgdir/usr/lib/aura-emerge/eselect-shim"
  install -Dm644 misc/eselect.bash-completion "$pkgdir/usr/share/aura-emerge/eselect-shim/eselect.bash-completion"
  install -Dm644 misc/_eselect "$pkgdir/usr/share/aura-emerge/eselect-shim/_eselect"
  install -Dm644 misc/eselect.fish "$pkgdir/usr/share/aura-emerge/eselect-shim/eselect.fish"
}
