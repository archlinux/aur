# Maintainer: Hoomaan Felfeli <hoomaanfelfeli@gmail.com>
# VCS package: builds whatever is on the default branch of the repository.

pkgname=tamasha-git
pkgver=r1.df07b85
pkgrel=1
pkgdesc="PotPlayer-style media player for Linux (PyQt6 + libmpv) - git version"
arch=('x86_64' 'aarch64')
url="https://github.com/hoomaanf/tamasha"
license=('GPL-3.0-or-later')
depends=('mpv' 'python-pyqt6')
optdepends=(
    'breeze: Breeze widget style and icons on KDE/Plasma'
    'papirus-icon-theme: alternative icon theme for the control bar'
    'ffmpeg: clip cutting and thumbnail fallback (planned)'
    'yt-dlp: play streams from URLs'
    'uchardet: subtitle encoding detection (planned)'
)
provides=('tamasha')
conflicts=('tamasha')
makedepends=('git' 'python' 'python-pyqt6' 'python-mpv' 'python-pip' 'gcc' 'patchelf')
# "tamasha::" pins the checkout directory to $srcdir/tamasha, whatever the repo is called
source=("tamasha::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/tamasha"
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$srcdir/tamasha"

    # Nuitka is not in the official repositories; fetch it into an isolated venv.
    python -m venv --system-site-packages "$srcdir/build-venv"
    "$srcdir/build-venv/bin/python" -m pip install --quiet --disable-pip-version-check nuitka

    ./packaging/build.sh \
        --python "$srcdir/build-venv/bin/python" \
        --output-dir "$srcdir/build"
}

package() {
    cd "$srcdir/tamasha"

    install -Dm755 "$srcdir/build/tamasha" "$pkgdir/usr/bin/tamasha"
    install -Dm644 packaging/tamasha.desktop "$pkgdir/usr/share/applications/tamasha.desktop"
    for icon in packaging/icons/hicolor/*/apps/tamasha.png; do
        size=$(basename "$(dirname "$(dirname "$icon")")")     # 16x16 .. 512x512
        install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$size/apps/tamasha.png"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
