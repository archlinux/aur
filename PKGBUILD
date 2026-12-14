# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.7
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


sha512sums_x86_64=('1ba4eed584f85d40bcb4017ccb83b8e7f197df341c8b5d8a0d5a78a27b2b8d40b6fb67953d56587971dd4044b71727646ced0ca9243ed13d5c841576c129016e')
sha512sums_aarch64=('1d48488238e57dbe30e0104f21b25affcf4f64d332cf2e84e433a70a31608b5d04394c1afeade9294e255ac5388731503863a4a210cc299588aa508232ffba82')

package() {
    # The archive extracts a single `lumo` binary at its root.
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo"

}
