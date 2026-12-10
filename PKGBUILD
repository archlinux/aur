# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
#
# PKGBUILD for the tunnelward-bin AUR package: the static binary from the
# signed, SLSA-attested GitHub Release. Rendered by
# scripts/render-packages.sh; do not edit the rendered copy by hand.
# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
pkgname=tunnelward-bin
pkgver=0.0.38
pkgrel=1
pkgdesc='Serve AI agents from behind a firewall with no inbound port'
arch=('x86_64' 'aarch64')
url='https://github.com/sebastienrousseau/tunnelward'
license=('GPL-3.0-only')
provides=('tunnelward')
conflicts=('tunnelward')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/tunnelward-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/tunnelward-$pkgver-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('d33b8787322e022431ba79aece6e9c68a1c0bde6b37d47a36c62f13594127a24')
sha256sums_aarch64=('f8043fa7b09dfc5cbb409d08bb2d571d4d381282b09270ce7d4de29f4f0939ee')

package() {
  cd "tunnelward-$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 tunnelward "$pkgdir/usr/bin/tunnelward"
  install -dm755 "$pkgdir/usr/share/man/man1" "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions" "$pkgdir/usr/share/fish/vendor_completions.d"
  ./tunnelward man >"$pkgdir/usr/share/man/man1/tunnelward.1"
  ./tunnelward completions bash >"$pkgdir/usr/share/bash-completion/completions/tunnelward"
  ./tunnelward completions zsh >"$pkgdir/usr/share/zsh/site-functions/_tunnelward"
  ./tunnelward completions fish >"$pkgdir/usr/share/fish/vendor_completions.d/tunnelward.fish"
  install -Dm644 -t "$pkgdir/usr/share/doc/tunnelward" README.md CHANGELOG.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/tunnelward" LICENSE-GPL LICENSE-MIT LICENSE-APACHE
}
