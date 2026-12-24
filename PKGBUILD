# Maintainer: spaciousejar <thedarkspacian@proton.me>

pkgname=vicine
pkgver=2.0.1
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
# TODO: replace SKIP with the `makepkg -g` output once the Rust release tag exists.
sha256sums=('6c8f5d79fabedfe5989b295dcd79d5f88296776ebe6d29b6c059ca351e3d7bf5')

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
