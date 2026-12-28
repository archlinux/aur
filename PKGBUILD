pkgname=samurai-mod-manager
pkgver=0.9.1.r1
_commit=555c9567d7bf16d44b3fd6a105e9b645c4d5caf4
_sha256=cab47d774e2770a953b284b8b8631a937d8164e54e0153c769022a0c2c6ad2f2
pkgrel=1
pkgdesc='Mod manager for Cyberpunk 2077 on Linux'
url='https://github.com/ptm4/cyberpunk2077-mod-manager-linux'
license=('GPL-3.0-or-later')
arch=('x86_64')
depends=('7zip')
optdepends=('unrar: Extract additional RAR formats' 'protontricks: Install Windows runtimes')
source=("samurai-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=("$_sha256")
_root="cyberpunk2077-mod-manager-linux-$_commit"
_id=io.github.ptm4.SamuraiModManager

_desktop() {
    install -Dm644 "$_root/samurai_mm/data/icon.png" "$pkgdir/usr/share/pixmaps/$_id.png"
    install -d "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/$_id.desktop" <<ENTRY
[Desktop Entry]
Type=Application
Name=Samurai Mod Manager
Exec=samurai-mm-gui
Icon=$_id
Terminal=false
Categories=Game;
StartupWMClass=$_id
ENTRY
}

_launchers() {
    local name
    install -d "$pkgdir/usr/bin"
    for name in samurai-mm samurai-mm-gui; do
        printf '#!/bin/sh\n%s\n' "$1" > "$pkgdir/usr/bin/$name"
        chmod 755 "$pkgdir/usr/bin/$name"
    done
}
arch=('any')
depends+=('python>=3.11' 'python-gobject' 'gtk4>=4.12')

package() {
    _desktop
    install -d "$pkgdir/usr/lib/samurai-mm"
    cp -r "$_root/samurai_mm" "$pkgdir/usr/lib/samurai-mm/"
    _launchers 'module=samurai_mm
[ "${0##*/}" = samurai-mm-gui ] && module=samurai_mm.gui
PYTHONPATH=/usr/lib/samurai-mm exec /usr/bin/python -P -m "$module" "$@"'
}
