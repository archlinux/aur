# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
#
# PKGBUILD for the tunnelward-bin AUR package: the static binary from the
# signed, SLSA-attested GitHub Release. Rendered by
# scripts/render-packages.sh; do not edit the rendered copy by hand.
# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
pkgname=tunnelward-bin
pkgver=0.0.32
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
sha256sums_x86_64=('9ae291c1d5b9d1cdff4c2edc44d622f949b5a32225346d64e0994f05fce816d4')
sha256sums_aarch64=('30e52fe8e845a8f235a71e1cae3b11d6d499c05142ea3f9549cd02ae9cbacf98')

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
