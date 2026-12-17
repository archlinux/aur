# Binary recipe for Arch Linux and the AUR (`tessera-tiling-bin`; the AUR already has a
# `tessera-bin` from another project). The payload is the portable Linux tarball of the
# release, which the public releases repository serves for x86_64 and aarch64: nothing is
# compiled here, because the source repository is private. The installed program is `tessera`.
# The sync workflow (repository_dispatch `tessera-release` with the exact tag, or a
# manual tag) writes `_tag`, the real checksums and `.SRCINFO` in place on main,
# then calls the publisher; publishing to the AUR happens automatically.
# PKGBUILD.worktree is the sibling that builds from a working tree for CI.
# makepkg consumes metadata variables and supplies srcdir/pkgdir.
# makepkg sets pkgname to the package being built inside each package function (SC2128).
# shellcheck disable=SC2034,SC2128,SC2154
pkgbase=tessera-tiling-bin
pkgname=(tessera-tiling-bin tessera-tiling-ui-gtk-bin tessera-tiling-ui-qt-bin)
pkgver=0.1.0alpha.3
pkgrel=1
pkgdesc='Tiling application for Xfce on X11 (Xfwm4 stays the window manager), prebuilt binaries'
arch=('x86_64' 'aarch64')
url='https://tesseratiling.app/'
license=('custom:LicenseRef-Tessera-EULA')
# The binaries are already stripped and carry no debug package.
options=('!strip' '!debug')
# _tag is the exact GitHub release tag; pkgver drops its hyphen because pacman
# forbids hyphens there. The hyphen is dropped (not underscored) on purpose:
# vercmp orders 0.1.0alpha.1 < 0.1.0, so an alpha install upgrades to stable,
# while 0.1.0_alpha.1 > 0.1.0 would block that upgrade.
_tag=0.1.0-alpha.3
_release="https://github.com/tessera-tiling/tessera-tiling/releases/download/$_tag"
# `tessera.service` is the unit of the release the tarball leaves out (its ExecStart names
# /usr/bin/tessera, which no portable layout has); it sits next to this file in the AUR.
source=('tessera.service')
source_x86_64=("tessera-$_tag-linux-x86_64.tar.gz::$_release/tessera-$_tag-linux-x86_64.tar.gz")
source_aarch64=("tessera-$_tag-linux-aarch64.tar.gz::$_release/tessera-$_tag-linux-aarch64.tar.gz")
sha256sums=('cc099d337e2fd2443547c07a77acfcff3f619172d38a9f9edafccc954d16c360') # template marker: the release workflow writes the real checksum
sha256sums_x86_64=('6fe7e10d2755e5e6c1ebc5c911fefeff54d5ea6bcb4f48c8e6c72f07a5ceb6dc') # template marker
sha256sums_aarch64=('54d1c918d64edfa2302c3e453daea87fc94aa23b9ad5b2326e1ec68cb7b83fbe') # template marker

_payload() {
    cd "$srcdir/tessera-$_tag-linux-$CARCH" || return
}

_license() {
    install -Dm644 usr/share/licenses/tessera/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 usr/share/licenses/tessera/THIRD_PARTY_LICENSES.txt \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES.txt"
}

package_tessera-tiling-bin() {
    # No UI provider and no window manager is required: each provider is its own package
    # the app finds at run time, and xfwm4 is the window manager of the Xfce/X11 profile
    # only, so a KDE or GNOME install does not pull it. pacman only lists them as optional.
    depends=('gcc-libs' 'glibc' 'libdbus')
    provides=("tessera-tiling=$pkgver")
    replaces=('tessera' 'tessera-tiling')
    conflicts=('tessera' 'tessera-tiling')
    optdepends=('systemd: optional user service (tessera.service)'
                'xfwm4: window manager of the Xfce on X11 profile'
                'tessera-tiling-ui-gtk-bin: GTK 4 UI provider'
                'tessera-tiling-ui-qt-bin: Qt 6 / Kirigami UI provider')
    _payload
    install -Dm755 usr/bin/tessera "$pkgdir/usr/bin/tessera"
    install -Dm755 usr/bin/tessera-layout-worker "$pkgdir/usr/bin/tessera-layout-worker"
    # Everything else of the payload that is not a provider plugin, the licenses or a
    # launcher: desktop entry, metainfo, icons, man page and shell completions.
    cp -a usr/share "$pkgdir/usr/"
    rm -rf "$pkgdir/usr/share/licenses/tessera"
    # Optional user unit: shipped, never enabled or started by the package.
    install -Dm644 "$srcdir/tessera.service" "$pkgdir/usr/lib/systemd/user/tessera.service"
    _license
}

package_tessera-tiling-ui-gtk-bin() {
    pkgdesc='GTK 4 UI provider plugin for Tessera, prebuilt'
    depends=("tessera-tiling-bin=$pkgver" 'gtk4>=4.18')
    # Loaded at run time when present; without it the provider falls back to plain GTK.
    optdepends=('libadwaita>=1.5: Adwaita look on GNOME')
    provides=("tessera-ui=$pkgver" "tessera-tiling-ui-gtk=$pkgver")
    replaces=('tessera-ui-gtk' 'tessera-tiling-ui-gtk')
    conflicts=('tessera-ui-gtk' 'tessera-tiling-ui-gtk')
    _payload
    install -Dm755 usr/lib/tessera/libtessera_ui_plugin_gtk.so \
        "$pkgdir/usr/lib/tessera/libtessera_ui_plugin_gtk.so"
    _license
}

package_tessera-tiling-ui-qt-bin() {
    pkgdesc='Qt 6 / Kirigami UI provider plugin for Tessera, prebuilt'
    # kdeclarative ships org.kde.kquickcontrols, which ShortcutDelegate.qml imports; without it
    # the whole Preferences window fails to load.
    depends=("tessera-tiling-bin=$pkgver" 'qt6-base' 'qt6-declarative' 'ki18n' 'kirigami'
             'kirigami-addons' 'kdeclarative')
    # The HUD loads the layer-shell overlay only on Wayland and falls back to a plain window.
    optdepends=('layer-shell-qt: layer-shell HUD overlay on Wayland')
    provides=("tessera-ui=$pkgver" "tessera-tiling-ui-qt=$pkgver")
    replaces=('tessera-ui-qt' 'tessera-tiling-ui-qt')
    conflicts=('tessera-ui-qt' 'tessera-tiling-ui-qt')
    _payload
    install -Dm755 usr/lib/tessera/libtessera_ui_plugin_qt.so \
        "$pkgdir/usr/lib/tessera/libtessera_ui_plugin_qt.so"
    _license
}
