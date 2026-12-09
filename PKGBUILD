# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
#
# PKGBUILD for the tunnelward-bin AUR package: the static binary from the
# signed, SLSA-attested GitHub Release. Rendered by
# scripts/render-packages.sh; do not edit the rendered copy by hand.
# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
pkgname=tunnelward-bin
pkgver=0.0.35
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
sha256sums_x86_64=('2343ca123dec5ae50ace69a47360a0f25f6b6e68a3398f876aa47d9680f72a67')
sha256sums_aarch64=('5d8c1ec5b8b13726fe6415629ae373e466244207b33d6ff3a4fd6f362e053265')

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
