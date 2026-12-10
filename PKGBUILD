# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.4
pkgrel=1
pkgdesc="Official Lumo Code CLI — your private coding environment, Proton's privacy-first AI assistant"
arch=('x86_64' 'aarch64')
url="https://github.com/ProtonLumo/lumo-code"
license=('GPL-3.0-only')
depends=()            # static musl binary, no runtime deps
provides=('lumo-code')
conflicts=('lumo-code')
options=('!debug')

source_x86_64=("https://lumo.protondownload.com/code/$pkgver/lumo-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("https://lumo.protondownload.com/code/$pkgver/lumo-aarch64-unknown-linux-musl.tar.gz")


sha512sums_x86_64=('29d5206ab4d79d743559b1b0f27f84c9e156c88623e1842dd5c08c91b22f58f1612f978705a02a959ff3055ff9c5493d7ad83d21ad0981afe5c7cc1e36d5b156')
sha512sums_aarch64=('33cb028cbdf855a37ae08bc9795fd49b517d05866ed09b94351167196b7f0e823ae78d8460f46a4983a73cabaef139878a563310ad99a41f01b0513c026312eb')

package() {
    # The archive extracts a single `lumo` binary at its root.
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo"

}
