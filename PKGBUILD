pkgname=samurai-mod-manager-uv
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
provides=("samurai-mod-manager=$pkgver")
conflicts=('samurai-mod-manager')
pkgdesc+=' (private Python dependencies built with uv)'
depends+=('python' 'gtk4>=4.12' 'gobject-introspection-runtime' 'cairo')
makedepends=('uv' 'meson-python' 'python-wheel' 'gobject-introspection')
source+=('https://files.pythonhosted.org/packages/1b/88/24aad4769bf866b5c408963912bfe79ddc9455c99c6489eb7ee2c17380bf/pygobject-3.58.2.tar.gz'
         'https://files.pythonhosted.org/packages/bb/5e/19ab2572981a996ce96b853a189d2dcced40506b67d9555a7568457abcf2/pycairo-1.29.2.tar.gz')
sha256sums+=('8247a76cf09b259e604d2d57320aecd5f4e904c20ce85604030f8678e3ea49e9'
             '3e69fff74fe64f5ba2dfa31f67c6bdf26413342574047437d2ac520d35e9a489')

build() {
    local -a pip=(uv pip install --offline --no-build-isolation --no-deps --python /usr/bin/python --target private)
    "${pip[@]}" ./pycairo-*.tar.gz
    PYTHONPATH="$srcdir/private" "${pip[@]}" ./pygobject-*.tar.gz
}

package() {
    _desktop
    install -d "$pkgdir/usr/lib/samurai-mm"
    cp -r private/. "$_root/samurai_mm" "$pkgdir/usr/lib/samurai-mm/"
    _launchers 'module=samurai_mm
[ "${0##*/}" = samurai-mm-gui ] && module=samurai_mm.gui
PYTHONPATH=/usr/lib/samurai-mm exec /usr/bin/python -PS -m "$module" "$@"'
}
