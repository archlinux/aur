# Maintainer: Hoomaan Felfeli <hoomaanfelfeli@gmail.com>
# VCS package: builds whatever is on the default branch of the repository.

pkgname=tamasha-git
pkgver=r1.df07b85
pkgrel=1
pkgdesc="PotPlayer-style media player for Linux (PyQt6 + libmpv) - git version"
arch=('any')
url="https://github.com/hoomaanf/tamasha"
license=('GPL-3.0-or-later')
depends=('python' 'python-pyqt6' 'python-mpv' 'mpv')
optdepends=(
    'breeze: Breeze widget style and icons on KDE/Plasma'
    'papirus-icon-theme: alternative icon theme for the control bar'
    'ffmpeg: clip cutting and thumbnail fallback (planned)'
    'yt-dlp: play streams from URLs'
    'uchardet: subtitle encoding detection (planned)'
)
provides=('tamasha')
conflicts=('tamasha')
makedepends=('git')
# "tamasha::" pins the checkout directory to $srcdir/tamasha, whatever the repo is called
source=("tamasha::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/tamasha"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$srcdir/tamasha"

    install -d "$pkgdir/usr/lib/tamasha"
    cp -r tamasha "$pkgdir/usr/lib/tamasha/"
    find "$pkgdir/usr/lib/tamasha" -name '__pycache__' -type d -prune -exec rm -rf '{}' +

    install -Dm755 packaging/bin/tamasha "$pkgdir/usr/bin/tamasha"
    install -Dm644 packaging/tamasha.desktop "$pkgdir/usr/share/applications/tamasha.desktop"
    for icon in packaging/icons/hicolor/*/apps/tamasha.png; do
        size=$(basename "$(dirname "$(dirname "$icon")")")     # 16x16 .. 512x512
        install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$size/apps/tamasha.png"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
