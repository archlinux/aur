# Maintainer: Kunobi Ninja <feedback@kunobi.ninja>
# This PKGBUILD is generated/updated by kunobi-ninja/kache CI on each stable
# release (pkgver + checksums refreshed, then pushed to the AUR). It installs
# the official prebuilt, statically linked musl binary from GitHub Releases.
pkgname=kache-bin
pkgver=2.6.0
pkgrel=1
pkgdesc='Content-addressed zero-copy build cache for Rust, C/C++ and more (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/kunobi-ninja/kache'
license=('Apache-2.0')
provides=('kache')
conflicts=('kache')
source_x86_64=("kache-$pkgver-x86_64.tar.gz::https://github.com/kunobi-ninja/kache/releases/download/v$pkgver/kache-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("kache-$pkgver-aarch64.tar.gz::https://github.com/kunobi-ninja/kache/releases/download/v$pkgver/kache-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('8777f1ed84f04a5951e1d556599e5ab5fbd25ce7f547e324a9392b7c82db958f')
sha256sums_aarch64=('5e7e27f5fedf0370003ea36f1c18b5493d58f0802830026a6d818fd2748cf7f0')

package() {
  cd "$srcdir"

  # Shell completions (kache ships a `completions` subcommand). Runs the
  # freshly-extracted native binary on the matching-arch build host.
  ./kache completions bash   > kache.bash
  ./kache completions zsh    > kache.zsh
  ./kache completions fish   > kache.fish
  ./kache completions elvish > kache.elvish

  install -Dm0755 kache        "$pkgdir/usr/bin/kache"
  if [[ -f kache-engine ]]; then
    install -Dm0755 kache-engine "$pkgdir/usr/bin/kache-engine"
  fi
  for launcher in kache-clang-cl kache-cl; do
    if [[ -f "$launcher" ]]; then
      install -Dm0755 "$launcher" "$pkgdir/usr/bin/$launcher"
    fi
  done
  install -Dm0644 kache.bash   "$pkgdir/usr/share/bash-completion/completions/kache"
  install -Dm0644 kache.zsh    "$pkgdir/usr/share/zsh/site-functions/_kache"
  install -Dm0644 kache.fish   "$pkgdir/usr/share/fish/vendor_completions.d/kache.fish"
  install -Dm0644 kache.elvish "$pkgdir/usr/share/elvish/lib/kache.elv"

  # Compiler-name farm (ccache's /usr/lib/ccache). Keep in sync with
  # kache_shims::farm::SHIM_NAMES (scripts/test-aur-install.py
  # checks). Symlink target is the installed path, not the extracted srcdir
  # binary.
  install -d "$pkgdir/usr/lib/kache"
  for name in cc c++ gcc g++ clang clang++ cargo rustdoc; do
    ln -s /usr/bin/kache "$pkgdir/usr/lib/kache/$name"
  done
  # Marks the farm so another kache on PATH skips it (see
  # kache_shims::farm::MARKER).
  install -Dm0644 /dev/null "$pkgdir/usr/lib/kache/.kache-shims"
}
