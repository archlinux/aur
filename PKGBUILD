# Maintainer: ParsaGP <psrzp1386@gmail.com>
pkgname=beatmapexporter-cli-bin
pkgver=2.8.1
pkgrel=1
pkgdesc="osu!lazer Beatmap Exporter utility - CLI version"
arch=("x86_64")
url="https://github.com/kabiiQ/BeatmapExporter"
license=("MIT")
depends=()
options=('!strip')
source=(
    "BeatmapExporterCLI::https://github.com/kabiiQ/BeatmapExporter/releases/download/v${pkgver}/linux-BeatmapExporterCLI"
)
noextract=()
sha256sums=(
    "05ff2bba5146b3b29b11f15cf2631deeef2429bb2e2eb896eb64799c02ca093a"
)

package() {
    # Move the downloaded binaries to /usr/bin
    install -Dm755 "$srcdir/BeatmapExporterCLI" "$pkgdir/usr/bin/beatmapexporter-cli"
}
