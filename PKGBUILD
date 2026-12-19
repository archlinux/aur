# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.10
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


sha512sums_x86_64=('da7395c6aac6ffec0528de6e45fcd0e04ae433f53c68f091147dfc9d16f5e508990ec1ce29496a41c717d2d2ffd22308500c5d9f33f724b8b62defb36547203d')
sha512sums_aarch64=('3b751a9b3c56da6de5859db7f17475f10a263b193ce41f6cb864987b09b9d9e82ccc257cf92c080b165fff94e10bc636fd7ac3b4f3d084964b0fb04d92094735')

package() {
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo-code"
}
