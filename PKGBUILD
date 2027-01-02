# The app built from its source for Arch Linux: one to copy for the AUR.
# What each package is for: docs/PACKAGING.md. After copying it for a new
# version, `updpkgsums` writes the source's checksum in place of SKIP.

pkgname=dopeiptv
pkgver=2.1.1
pkgrel=1
pkgdesc='IPTV player for Xtream Codes, M3U playlists and Stalker portals, the TV servers at home and Jellyfin, Emby and Plex'
arch=('x86_64' 'aarch64')
url='https://github.com/slimture/dopeIPTV'
license=('GPL-3.0-or-later')
depends=(
    'python'
    'python-pyqt6'
    'python-requests'
    'python-cryptography'
    'qt6-svg'
    'openssl'
    'alsa-lib'
    'hicolor-icon-theme'
)
makedepends=(
    'git'
    'rust'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
optdepends=(
    'libpulse: the sound outputs by name, and sound sent untouched to an amplifier'
    'libva: hardware decoding with VA-API'
    'vulkan-icd-loader: hardware decoding with Vulkan'
    'qt6-imageformats: posters and logos in WebP'
    'yt-dlp: YouTube, Twitch and similar sites'
    'python-pysdl2: game controllers in TV mode'
)
source=("dopeIPTV::git+https://github.com/slimture/dopeIPTV.git#tag=v${pkgver}")
sha256sums=('6da64b037914b21a3325ccecb7dce926403f905f828dc7b5b5c994e59e477a99')

build() {
    cd dopeIPTV
    # setup.py builds the player in player/ too, with cargo and no network.
    python -m build --wheel --no-isolation
}

package() {
    cd dopeIPTV
    python -m installer --destdir="$pkgdir" dist/*.whl
    # The window is tied to an entry of exactly this name (Wayland).
    install -Dm644 dopeiptv.desktop "$pkgdir/usr/share/applications/dopeiptv.desktop"
    local size
    for size in 32 48 64 128 256; do
        install -Dm644 "packaging/icons/io.github.slimture.dopeIPTV-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/dopeiptv.png"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
