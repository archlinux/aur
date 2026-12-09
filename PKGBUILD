# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: GPL-3.0-only
#
# PKGBUILD for the tunnelward-bin AUR package: the static binary from the
# signed, SLSA-attested GitHub Release. Rendered by
# scripts/render-packages.sh; do not edit the rendered copy by hand.
# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
pkgname=tunnelward-bin
pkgver=0.0.33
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
sha256sums_x86_64=('8467140ed6f51441fee95e05c06503b4d0c332d83d03b1d05273924685764668')
sha256sums_aarch64=('df779a8ac0dc23fc62ec415f0fe5cba20f4d8f48af570e04fd9be5d2f2d49897')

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
