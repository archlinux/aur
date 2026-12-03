# Maintainer: Mikhail Velichko <efklid at gmail dot com>
# Contributor: Moon Sungjoon <sumoon at seoulsaram dot org>
# Contributor: Hurstel Alexandre <alexandre at hurstel dot eu>
# Contributor: Tobias Manske <aur at rad4day dot de>
# Contributor: Mikata Riko <sanbikappa at qq dot com>

pkgname=xp-pen-tablet
pkgver=4.0.21
pkgrel=1
_vendor_rel=260916
pkgdesc='Official XP-Pen graphics tablet driver and configuration utility'
arch=('x86_64')
url='https://www.xp-pen.com/download/index.html'
license=('LicenseRef-XPPen' 'LGPL-3.0-only' 'ICU')
depends=('bash' 'coreutils' 'dbus' 'fontconfig' 'freetype2' 'glib2' 'glibc' 'libgcc'
         'libglvnd' 'libice' 'libsm' 'libstdc++' 'libusb' 'libx11' 'libxcb'
         'libxext' 'libxi' 'libxrandr' 'libxrender' 'libxtst' 'sed' 'systemd' 'zlib')
optdepends=('xdg-utils: open links from the driver'
            'xorg-xwayland: use the driver in a Wayland session')
backup=('usr/lib/pentablet/conf/xppen/config.xml'
        'usr/lib/pentablet/conf/xppen/dialogpos.ini'
        'usr/lib/pentablet/conf/xppen/language.ini'
        'usr/lib/pentablet/conf/xppen/name_config.ini')
options=('!strip' '!debug')
install="$pkgname.install"

source=("https://download01.xp-pen.com/file/2026/11/XPPenLinux-${pkgver}_${_vendor_rel}.tar.gz"
        'ICU-56-LICENSE.html::https://raw.githubusercontent.com/unicode-org/icu/release-56-1/icu4c/license.html')
sha512sums=('07f9fae78ec24a7541e8a2b8d8f33c6fb9d7f5310e35b8d3b7f7a36429001b964812abee081078b923aedb8a554daf36601489c435783129ce5b09d4cc7c5020'
            '2e4edc231c0a37c4e60f2d4923b30ad37e7fb6563987419d2617d0d5fbe3010544ac9f63428bc1ab3b1f74bb52857f20dc189215a40eed6234bf3e047653e8e3')

package() {
    local appdir="$pkgdir/usr/lib/pentablet"
    local licensedir="$pkgdir/usr/share/licenses/$pkgname"
    local config

    cp -dr --no-preserve=ownership "XPPenLinux${pkgver}/App/usr" "$pkgdir/"

    # Both launch paths use XCB and the same per-user lock location.
    # Disable X11 session restoration for this process.
    sed -i '/^export LD_LIBRARY_PATH$/a\
export QT_QPA_PLATFORM=xcb\
if [ -n "$XDG_RUNTIME_DIR" ]; then export TMPDIR="$XDG_RUNTIME_DIR"; fi\
unset SESSION_MANAGER
s|^\$dirname/\$appname "\$@"$|exec "$dirname/$appname" "$@"|' "$appdir/PenTablet.sh"

    for config in "${backup[@]}"; do
        chown root:users "$pkgdir/$config"
        chmod 0664 "$pkgdir/$config"
    done
    chmod 0644 "$appdir"/lib/*.so.* "$appdir/platforms/libqxcb.so"
    chmod 0644 "$pkgdir/usr/share/applications/xppentablet.desktop"
    chmod 0644 "$pkgdir/usr/share/icons/hicolor/256x256/apps/xppentablet.png"

    install -Dm644 "$appdir/doc/EULA" "$licensedir/LICENSE"
    install -m644 -t "$licensedir" "$appdir/doc/ThirdPartyLibraries.html" ICU-56-LICENSE.html

    install -d "$pkgdir"/usr/lib/{tmpfiles.d,udev/rules.d,systemd/user}
    # Pacman can retain local files and their permissions during an upgrade.
    {
        printf '%s\n' 'd /usr/lib/pentablet/conf/xppen 2775 root users - -'
        printf 'z /%s 0664 - users - -\n' "${backup[@]}"
    } > "$pkgdir/usr/lib/tmpfiles.d/$pkgname.conf"

    # Apply the USB mode after 50-udev-default.rules and tag devices before 73-seat-late.rules.
    cat > "$pkgdir/usr/lib/udev/rules.d/69-xp-pen-tablet.rules" <<'EOF'
KERNEL=="uinput", SUBSYSTEM=="misc", MODE="0660", TAG+="uaccess", OPTIONS+="static_node=uinput"
SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTR{idVendor}=="28bd", MODE="0660", TAG+="uaccess"
EOF

    cat > "$pkgdir/usr/lib/systemd/user/xppentablet.service" <<'EOF'
[Unit]
Description=XPPen Driver
Requires=xdg-desktop-autostart.target
After=xdg-desktop-autostart.target

[Service]
Environment=TMPDIR=%t
ExecStart=/usr/lib/pentablet/PenTablet.sh /mini

[Install]
WantedBy=xdg-desktop-autostart.target
EOF
}
