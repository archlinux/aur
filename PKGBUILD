# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation>
pkgname=byteswarm
pkgver=0.9.292
pkgrel=1
pkgdesc="Survivors-like action game: 20 stages of enemy swarms, weapon evolutions and New Game+ (offline Electron build)"
arch=('any')
url="https://github.com/TheAssFoundation/BYTESWARM"
# Game code AGPL; Dink Smallwood tree art under its own zlib-style license; Glitch Goblin font OFL;
# Dungeon Crawl tiles and some SFX CC0; cave and stairs art CC BY 3.0. Full notices in ATTRIBUTION.md.
license=('AGPL-3.0-or-later' 'LicenseRef-RTDink' 'OFL-1.1' 'CC0-1.0' 'CC-BY-3.0')
# Runs on the system Electron; the app only uses long-stable APIs.
depends=('electron' 'hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e8c2f1b8507bced8667cce8026513ab46a7edcdf184e107cc21ee9afdde949ca')

package() {
    cd "BYTESWARM-$pkgver"
    local app="$pkgdir/usr/lib/$pkgname"

    # Electron shell
    install -Dm644 electron/main.js "$app/main.js"
    install -Dm644 electron/package.json "$app/package.json"
    install -Dm644 electron/icon.png "$app/icon.png"

    # Game files: everything in the repo except git metadata, packaging and the Windows launcher
    install -dm755 "$app/game"
    find . -mindepth 1 -maxdepth 1 \
        ! -name '.git*' ! -name electron ! -name packaging ! -name scripts \
        ! -name '*.bat' ! -name '*.ps1' \
        -exec cp -r --no-preserve=ownership -t "$app/game" {} +
    find "$app/game" -type d -exec chmod 755 {} +
    find "$app/game" -type f -exec chmod 644 {} +

    install -Dm755 packaging/byteswarm.sh "$pkgdir/usr/bin/byteswarm"
    install -Dm644 packaging/byteswarm.desktop "$pkgdir/usr/share/applications/byteswarm.desktop"
    install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/byteswarm.svg"
    install -Dm644 electron/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/byteswarm.png"

    # Licenses and third-party notices
    local lic="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 LICENSE "$lic/LICENSE"
    install -Dm644 ATTRIBUTION.md "$lic/ATTRIBUTION.md"
    install -Dm644 attribution/RTDINK-LICENSE.md "$lic/RTDINK-LICENSE.md"
    install -Dm644 assets/glitch-goblin/License.txt "$lic/OFL-Glitch-Goblin.txt"
    cp -r --no-preserve=ownership attribution "$lic/attribution"
    find "$lic" -type d -exec chmod 755 {} +
}
