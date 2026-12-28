# Maintainer: spaciousejar <thedarkspacian@proton.me>

pkgname=vicine
pkgver=2.0.2
pkgrel=1
pkgdesc="Search, stream, and download movies, series and anime from the terminal"
arch=('x86_64' 'aarch64')
url="https://github.com/spaciousejar/vicine-cli"
license=('GPL-3.0-or-later')
depends=('curl' 'fzf' 'mpv')
optdepends=('yt-dlp: downloads'
            'ffmpeg: fallback downloader when yt-dlp is absent'
            'vlc: alternative player'
            'rofi: alternative selection menu'
            'dmenu: alternative selection menu')
makedepends=('cargo')
source=("${url}/archive/v${pkgver}.tar.gz")
# The release AUR workflow updates pkgver and sha256sums on publish.
sha256sums=('65c13a66a654a16b955fd1694e30c5e2f769a23cd49b40711eee7d88038766a8')

prepare() {
    cd "${pkgname}-cli-${pkgver}"
    cargo fetch --locked
}

build() {
    cd "${pkgname}-cli-${pkgver}"
    cargo build --release --frozen
}

check() {
    cd "${pkgname}-cli-${pkgver}"
    cargo test --release --frozen
}

package() {
    cd "${pkgname}-cli-${pkgver}"
    install -Dm755 target/release/vicine "${pkgdir}/usr/bin/vicine"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
