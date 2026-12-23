# Maintainer: Syl <arch@mail.roidagaubert.net>
# Repack of the official static Lumo Code release from Proton's CDN.
# Upstream: https://github.com/ProtonLumo/lumo-code
# Releases: https://lumo.protondownload.com/code/<version>/

pkgname=lumo-code-bin
pkgver=0.6.10
pkgrel=2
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


sha512sums_x86_64=('eec07bdec1902a3b49af0dc8847630e1096522a35fa8f4333a28eb0919e8a983cc01a8881053ed6238dee901c975b68a2c39e3caa29ac29a06d2732a12d29edc')
sha512sums_aarch64=('d1adcddc6352d521359835162a84b6a50f6961be09051025646a82972fad06f733821ffc2e4c548af85f515f5f7624f497f50f703033daad3d4bf18bdc34c212')

package() {
    install -Dm755 "$srcdir/lumo" "$pkgdir/usr/bin/lumo-code"
}
