# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.1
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


sha512sums_x86_64=('90a1132fb686146d607b8c7c3f07a4930524a0cda586ff9db4c12dca56de103f25a8f5e4606536048152c4dfd6575808eec87a9f4592601af5182298726cd264')
sha512sums_aarch64=('5dd893724479efd3d03b4d73eb1184f43cf344660526166670aa1a0e2c12276e32eed402cf8ca8607f530de73c41d4245f7d4f30025d83f5084202ec0579ac06')

package() {
    # The archive extracts a single `lumo` binary at its root.
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo"

}
