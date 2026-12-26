# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=assified-desktop-big-picture
pkgver=1.0.2
pkgrel=1
pkgdesc='Steam Deck-style Big Picture with Gamescope and MangoApp on your existing desktop'
arch=('any')
url="https://github.com/TheAssFoundation/$pkgname"
license=('MIT')
depends=('python' 'python-pyqt6' 'qt6-svg' 'qt6-wayland' 'gamescope' 'xorg-xwayland' 'mangohud' 'steam' 'procps-ng' 'systemd')
optdepends=('libnotify: desktop notifications' 'wayland-utils: Wayland diagnostics' 'libkscreen: KDE display diagnostics')
checkdepends=('desktop-file-utils')
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/TheAssFoundation/$pkgname/tar.gz/refs/tags/v$pkgver")
sha256sums=('e2e984d852806398293efcc47b5802d62b4c8c3a8259696600be3e9b8e4a2f59')

check() {
    cd "$pkgname-$pkgver"
    desktop-file-validate desktop/*.desktop
    local f
    for f in bin/* hooks/*; do sh -n "$f"; done
    python -B -E -s - <<'PY'
import session, window, launcher
args = session.build_command(session.Settings(), None, 'gamescope', '/usr/bin/steam', {'WAYLAND_DISPLAY':'wayland-0', 'XDG_SESSION_TYPE':'wayland'})
assert args == 'gamescope --backend wayland -f -e -W 3840 -H 2160 -w 3840 -h 2160 -r 120 --hdr-enabled --adaptive-sync --force-grab-cursor --mangoapp -- /usr/bin/steam -gamepadui -steamos3'.split()
import os
for hdr, inherited in ((True, '0'), (False, '1')):
    os.environ['DXVK_HDR'] = inherited
    assert session.nested_env(session.Settings(hdr=hdr))['DXVK_HDR'] == str(int(hdr))
PY
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm644 -t "$pkgdir/usr/lib/$pkgname" *.py *.svg
    install -Dm755 -t "$pkgdir/usr/lib/$pkgname/hooks" hooks/steamos-session-select
    install -Dm755 -t "$pkgdir/usr/bin" bin/*
    install -Dm644 -t "$pkgdir/usr/share/applications" desktop/*.desktop
    install -Dm644 icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/gamescope-desktop.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
