# Maintainer: Jozef Gaal <preklady@mayday.sk>
pkgname=pakchan
pkgver=2.3.1
pkgrel=1
pkgdesc="GTK4 package manager for Manjaro/Arch with real changelogs for Pacman, AUR, Flatpak, and Snap"
arch=('any')
url="https://github.com/dodog/pakchan"
license=('MIT')
depends=('python' 'python-gobject' 'gtk4' 'libadwaita>=1.5' 'pacman-contrib' 'polkit')
makedepends=('gettext')
optdepends=('yay: AUR install and update detection'
            'paru: AUR install and update detection (alternative to yay)'
            'git: AUR PKGBUILD review and git-based changelog fallback'
            'flatpak: Flatpak search, install and update detection'
            'snapd: Snap support'
            'vte4: embedded terminal for update output')
source=("$pkgname-$pkgver.tar.gz::https://github.com/dodog/pakchan/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d876a4f4df61bf0fae1946597d653dcb535c330431b8a1c278003e28e4c37213')

package() {
    cd "$srcdir/$pkgname-$pkgver"

    # The app is pakchan.py plus the pakchan_core package next to it. Both go under /usr/share
    # and are launched via a thin wrapper (python finds pakchan_core in the script's own folder).
    install -Dm755 pakchan.py "$pkgdir/usr/share/$pkgname/pakchan.py"
    find pakchan_core -name '*.py' -exec install -Dm644 '{}' "$pkgdir/usr/share/$pkgname/{}" \;
    # Compile now: /usr/share is not writable at run time, so it would be compiled on every start
    python -m compileall -q -s "$pkgdir" "$pkgdir/usr/share/$pkgname"
    install -Dm755 /dev/stdin "$pkgdir/usr/bin/pakchan" <<'EOF'
#!/bin/sh
exec python3 /usr/share/pakchan/pakchan.py "$@"
EOF

    # Desktop launcher (with its translations) + icons
    msgfmt --desktop --template=sk.mayday.pakchan.desktop -d po \
        -o sk.mayday.pakchan.desktop.translated
    install -Dm644 sk.mayday.pakchan.desktop.translated \
        "$pkgdir/usr/share/applications/sk.mayday.pakchan.desktop"
    install -Dm644 icons/sk.mayday.pakchan.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/sk.mayday.pakchan.svg"
    install -Dm644 icons/sk.mayday.pakchan.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/sk.mayday.pakchan.png"

    # Translations: po/<lang>.po -> /usr/share/locale/<lang>/LC_MESSAGES/pakchan.mo
    for po in po/*.po; do
        [ -e "$po" ] || continue
        lang=$(basename "$po" .po)
        install -d "$pkgdir/usr/share/locale/$lang/LC_MESSAGES"
        msgfmt "$po" -o "$pkgdir/usr/share/locale/$lang/LC_MESSAGES/pakchan.mo"
    done

    # License
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
