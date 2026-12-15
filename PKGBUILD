# Maintainer: jenrant <jera_aur@protonmail.com>

pkgname=midscroll
pkgver=1.15
pkgrel=1
pkgdesc="Windows-style middle-button drag autoscroll (evdev-based, works on Wayland and X11)"
arch=('any')
url="https://github.com/gnhen/midscroll"
license=('Unlicense')
depends=('gtk4' 'gtk4-layer-shell' 'librsvg' 'polkit' 'python' 'python-cairo' 'python-evdev' 'python-gobject')
optdepends=('kdotool: autoscroll cursor and Wayland focus detection'
            'xorg-xprop: focus detection on X11 (app blacklist)')
source=("midscroll-$pkgver.tar.gz::https://github.com/gnhen/midscroll/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('8f0133be724b231ed7443fa1184491b92b5a071e5ac0a8b3a7d97300ed96c4fa')

package() {
    cd "$srcdir/midscroll-$pkgver"

    install -Dm755 midscroll.py "$pkgdir/usr/bin/midscroll"
    install -Dm755 midscroll-overlay.py "$pkgdir/usr/bin/midscroll-overlay"
    install -Dm755 midscroll-settings.py "$pkgdir/usr/bin/midscroll-settings"
    install -Dm755 midscroll-apply.py "$pkgdir/usr/bin/midscroll-apply"

    install -Dm644 io.github.gnhen.midscroll.Settings.desktop \
        "$pkgdir/usr/share/applications/io.github.gnhen.midscroll.Settings.desktop"
    install -Dm644 io.github.gnhen.midscroll.Settings.metainfo.xml \
        "$pkgdir/usr/share/metainfo/io.github.gnhen.midscroll.Settings.metainfo.xml"
    install -Dm644 io.github.gnhen.midscroll.policy \
        "$pkgdir/usr/share/polkit-1/actions/io.github.gnhen.midscroll.policy"

    install -Dm644 systemd/midscroll.service \
        "$pkgdir/usr/lib/systemd/system/midscroll.service"
    install -Dm644 systemd/midscroll-overlay.service \
        "$pkgdir/usr/lib/systemd/user/midscroll-overlay.service"

    install -Dm644 icons/move-vertical.svg \
        "$pkgdir/usr/share/midscroll/move-vertical.svg"
    install -Dm644 icons/move-vertical.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/midscroll.svg"

    install -Dm644 midscroll.conf "$pkgdir/etc/midscroll.conf"
    install -Dm644 README.md "$pkgdir/usr/share/doc/midscroll/README.md"
    install -Dm644 SECURITY.md "$pkgdir/usr/share/doc/midscroll/SECURITY.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/midscroll/LICENSE"
}
