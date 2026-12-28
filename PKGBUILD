pkgname=samurai-mod-manager-appimage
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
pkgdesc+=' (AppImage built from source)'
depends+=('glibc' 'fuse2' 'fontconfig' 'hicolor-icon-theme' 'shared-mime-info')
makedepends=('squashfs-tools' 'python' 'python-gobject' 'gtk4>=4.12')
options=('!strip' '!debug')
# GitHub's asset API requires an octet-stream request for the binary.
DLAGENTS=('https::/usr/bin/curl -qgC - -fL --retry 3 -H Accept:application/octet-stream -o %o %u')
source+=('runtime-657374641::https://api.github.com/repos/AppImage/type2-runtime/releases/assets/657374641')
sha256sums+=('617aa77314d57c8b8e4fae9c3f0b35af7b30d5529cb69e98f64f92510ed98a46')
noextract=('runtime-657374641')

build() {
    local app="$srcdir/AppDir" lib py
    py=$(basename "$(readlink -f /usr/bin/python)")
    mkdir -p "$app/usr/lib/girepository-1.0" "$app/usr/bin" "$app/usr/share/glib-2.0/schemas"
    cp -r "$_root/samurai_mm" "$app/"
    cp "$_root/samurai_mm/data/icon.png" "$app/$_id.png"
    ln -sf "$_id.png" "$app/.DirIcon"
    printf '[Desktop Entry]\nType=Application\nName=Samurai Mod Manager\nExec=AppRun\nIcon=%s\nCategories=Game;\n' "$_id" > "$app/$_id.desktop"
    # Copy only files owned by these packages, excluding unrelated site packages.
    pacman -Qlq python python-gobject | grep -E "^/usr/(bin/$py$|lib/$py/)" |
        grep -v '/$' | xargs -d '\n' cp --parents -t "$app"
    cp /usr/lib/girepository-1.0/{freetype2-2.0,HarfBuzz-0.0}.typelib "$app/usr/lib/girepository-1.0/"
    cp /usr/lib/girepository-1.0/{GLib,GObject,Gio,GModule,GdkPixbuf}-2.0.typelib \
       /usr/lib/girepository-1.0/{Gtk,Gdk,Gsk}-4.0.typelib \
       /usr/lib/girepository-1.0/{Graphene,Pango,PangoCairo,cairo}-1.0.typelib \
       "$app/usr/lib/girepository-1.0/"
    cp /usr/share/glib-2.0/schemas/{org.gtk.*.xml,org.gnome.desktop.*.xml} "$app/usr/share/glib-2.0/schemas/"
    glib-compile-schemas "$app/usr/share/glib-2.0/schemas"
    # Keep the host's glibc and graphics drivers.
    for lib in /usr/lib/libgtk-4.so.1 /usr/lib/libgirepository-2.0.so.0; do
        cp -L "$lib" "$app/usr/lib/"
    done
    ldd "$app"/usr/bin/python* "$app"/usr/lib/*.so* "$app"/usr/lib/"$py"/lib-dynload/*.so \
        "$app"/usr/lib/"$py"/site-packages/gi/*.so |
        awk '$2 == "=>" && $3 ~ /^\// {print $3}' | sort -u |
        grep -Ev '/lib(c|m|dl|rt|pthread|resolv|util)\.so\.' | xargs cp -L -t "$app/usr/lib/"
    cat > "$app/AppRun" <<'RUN'
#!/bin/sh
cd_app=$(dirname "$(readlink -f "$0")")
export LD_LIBRARY_PATH="$cd_app/usr/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export GI_TYPELIB_PATH="$cd_app/usr/lib/girepository-1.0"
export XDG_DATA_DIRS="$cd_app/usr/share:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
export PYTHONHOME="$cd_app/usr" PYTHONPATH="$cd_app" PYTHONDONTWRITEBYTECODE=1
module=samurai_mm.gui
if [ "$1" = --cli ]; then module=samurai_mm; shift; fi
exec "$cd_app"/usr/bin/python3.* -P -m "$module" "$@"
RUN
    chmod +x "$app/AppRun"
    mksquashfs "$app" filesystem.squashfs -noappend -all-root -no-progress
    cat runtime-657374641 filesystem.squashfs > Samurai.AppImage
}

package() {
    _desktop
    install -Dm755 Samurai.AppImage "$pkgdir/opt/samurai-mm/Samurai.AppImage"
    _launchers 'if [ "${0##*/}" = samurai-mm ]; then set -- --cli "$@"; fi
exec /opt/samurai-mm/Samurai.AppImage "$@"'
}
