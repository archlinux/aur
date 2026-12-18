# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.9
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


sha512sums_x86_64=('ac076ff912c4da3632b57c90356d0bfd784660a8859c3d0bb9e09d8d97a0f443a20ac6696e726e15ca7c59e036f013be0608b310cec1969d77219876a4afc5a8')
sha512sums_aarch64=('6bce505204c5d03cb88cd136a2fc8dbe670e905787008ff8b621ad56a7acfc1ecbc21452dd174279184ce48853351e39694fe791a48e4a1b70efa98f7411c034')

package() {
    # The archive extracts a single `lumo` binary at its root.
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo"

}
