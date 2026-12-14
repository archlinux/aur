# Maintainer: birdayz <https://github.com/birdayz>
# AUR package kaf-bin: the prebuilt, statically linked release binaries.
# Rendered by `cargo run -p xtask -- render` on every release; @-placeholders
# are filled in from the release archives. Siblings: kaf-git (builds from source)
# and kaf-desktop-bin (the desktop app).
pkgname=kaf-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Kafka CLI, terminal UI and MCP server, inspired by kubectl and docker'
arch=('x86_64' 'aarch64')
url='https://github.com/birdayz/kaf'
license=('Apache-2.0')
provides=('kaf')
conflicts=('kaf' 'kaf-git')
options=('!strip' '!debug')
_tag='v1.0.0'
source_x86_64=("kaf-$pkgver-linux-amd64.tar.gz::$url/releases/download/$_tag/kaf_${_tag}_linux_amd64.tar.gz")
source_aarch64=("kaf-$pkgver-linux-arm64.tar.gz::$url/releases/download/$_tag/kaf_${_tag}_linux_arm64.tar.gz")
sha256sums_x86_64=('4a8dbd7a9273920f69bca3d48260f62c205ca5e1a7aae355fc7b2237e9cc0ef7')
sha256sums_aarch64=('1a718ab6bf760a37bf54fb5b7dd5f74ad6245d3234f4e04a5b1df951239f8dba')

package() {
  install -Dm755 kaf "$pkgdir/usr/bin/kaf"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  for page in man/*.1; do
    install -Dm644 "$page" "$pkgdir/usr/share/man/man1/$(basename "$page")"
  done
  install -Dm644 completions/kaf.bash "$pkgdir/usr/share/bash-completion/completions/kaf"
  install -Dm644 completions/_kaf "$pkgdir/usr/share/zsh/site-functions/_kaf"
  install -Dm644 completions/kaf.fish "$pkgdir/usr/share/fish/vendor_completions.d/kaf.fish"
  # kubectl plugin: kubectl runs kubectl-kaf, kaf then shows "kubectl kaf" in its usage.
  ln -s kaf "$pkgdir/usr/bin/kubectl-kaf"
}
