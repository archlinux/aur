# Maintainer: lingdiansr <lingdiansr@users.noreply.github.com>
#
# riri (remote-niri) — a niri-compatible compositor that can be driven and
# captured remotely. It ships its own ScreenCast + RemoteDesktop portal backend.
#
# The compositor package provides and conflicts with niri, so it replaces an
# installed niri/biri in place: /usr/bin/niri, niri-session,
# ~/.config/niri/config.kdl, the `niri` desktop identity and the niri-ipc
# surface are all unchanged.

pkgbase=riri-git
pkgname=(riri-git riri-portal-git)
# riri tracks niri's calendar release line, and `provides=niri=$pkgver` has to
# satisfy a dependency that asks for niri 26.04. The tagged release adds a
# sub-version on top, so both the release identity and the niri compatibility
# stay truthful.
_tag=riri-v0.1.0
pkgver=26.04.1
pkgrel=1
pkgdesc="Scrollable-tiling Wayland compositor with remote desktop support"
arch=(x86_64 aarch64)
url="https://github.com/lingdiansr/riri"
license=(GPL-3.0-or-later)
options=(!debug !lto)

# Derived from `readelf -d` on the built binaries, not guessed: one entry per
# directly linked shared object. glibc, libgcc and systemd-libs are covered by
# the base group / namcap's implicit set, so they are not repeated.
depends_compositor=(cairo glib2 libdisplay-info libinput libpipewire libxkbcommon
                    mesa pango pixman seatd)
depends_portal=(glib2 gtk4 libadwaita)

makedepends=(clang git rust pkgconf)

optdepends=('fuzzel: application launcher'
            'waybar: status bar'
            'alacritty: terminal emulator'
            'mako: notification daemon'
            'swaybg: wallpaper tool'
            'swaylock: screen locker'
            'xdg-desktop-portal-gtk: portals riri does not implement'
            'gnome-keyring: secret portal'
            'polkit-gnome: privilege prompts')

source=("$url/archive/refs/tags/$_tag.tar.gz")
# GitHub's archive has one top-level directory named after the repository and the
# tag, not after the package: riri-riri-v0.1.0/.
_srcdir=riri-riri-v0.1.0

b2sums=('b863ac9aa51f0e256c113ac18c5a30143af647ab3de03523798f41e6b6e4c53828d8e553963753b8c1a19a1cc4f741da99449032b42a3b6094baeb48a569eb53')

build() {
    cd "$srcdir/$_srcdir"
    export CARGO_TARGET_DIR="$srcdir/$_srcdir/target"

    # `remote` is what adds org.riri.Remote1, EIS and the privacy shield. A
    # default build must stay possible, so it is opt-in here, not in the manifest.
    cargo build --locked --release --package niri --bin niri --features remote
    cargo build --locked --release --package niri --bin riri-sunshine --features remote

    # The portal has its own manifest and lockfile, excluded from the workspace
    # so GTK4/libadwaita and Tokio never enter the compositor build.
    cargo build --locked --release --manifest-path portal/Cargo.toml
}

package_riri-git() {
    pkgdesc="Scrollable-tiling Wayland compositor with remote desktop support"
    depends=("${depends_compositor[@]}")
    provides=("niri=$pkgver")
    conflicts=('niri' 'niri-git' 'niri-bin' 'biri' 'biri-git')
    optdepends+=("riri-portal-git: ScreenCast and RemoteDesktop backend")

    cd "$srcdir/$_srcdir"
    local bin="$srcdir/$_srcdir/target/release"

    install -Dm755 "$bin/niri" "$pkgdir/usr/bin/niri"
    install -Dm755 "$bin/riri-sunshine" "$pkgdir/usr/bin/riri-sunshine"
    install -Dm755 resources/niri-session "$pkgdir/usr/bin/niri-session"

    install -Dm644 resources/niri.desktop \
        "$pkgdir/usr/share/wayland-sessions/niri.desktop"
    sed -i 's/^Name=Niri$/Name=Riri/' "$pkgdir/usr/share/wayland-sessions/niri.desktop"

    install -Dm644 resources/niri.service "$pkgdir/usr/lib/systemd/user/niri.service"
    install -Dm644 resources/niri-shutdown.target \
        "$pkgdir/usr/lib/systemd/user/niri-shutdown.target"

    install -Dm644 resources/default-config.kdl \
        "$pkgdir/usr/share/doc/riri/default-config.kdl"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/riri/LICENSE"

    cp -R resources/shaders "$pkgdir/usr/share/doc/riri/shaders"
    find "$pkgdir/usr/share/doc/riri/shaders" -type d -exec chmod 755 {} +
    find "$pkgdir/usr/share/doc/riri/shaders" -type f -exec chmod 644 {} +
    chmod 755 "$pkgdir"/usr/share/doc/riri/shaders/scripts/*

    mkdir -p "$pkgdir"/usr/share/bash-completion/completions \
             "$pkgdir"/usr/share/fish/vendor_completions.d \
             "$pkgdir"/usr/share/zsh/site-functions
    "$bin/niri" completions bash \
        > "$pkgdir/usr/share/bash-completion/completions/niri"
    "$bin/niri" completions fish \
        > "$pkgdir/usr/share/fish/vendor_completions.d/niri.fish"
    "$bin/niri" completions zsh \
        > "$pkgdir/usr/share/zsh/site-functions/_niri"
}

package_riri-portal-git() {
    pkgdesc="riri portal backend (ScreenCast + RemoteDesktop)"
    depends=("${depends_portal[@]}" "riri-git=$pkgver")

    cd "$srcdir/$_srcdir"
    local bin="$srcdir/$_srcdir/target/release"

    install -Dm755 "$bin/riri-portal" "$pkgdir/usr/lib/riri-portal"

    install -Dm644 portal/data/riri.portal \
        "$pkgdir/usr/share/xdg-desktop-portal/portals/riri.portal"
    install -Dm644 portal/data/org.freedesktop.impl.portal.desktop.riri.service \
        "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.riri.service"
    install -Dm644 portal/data/riri-portal.service \
        "$pkgdir/usr/lib/systemd/user/riri-portal.service"

    # The compositor always announces XDG_CURRENT_DESKTOP=niri (src/main.rs), so
    # the desktop-specific file a real session reads is niri-portals.conf. It
    # keeps biri's other keys and only adds the two interfaces riri provides.
    install -Dm644 portal/data/niri-portals.conf \
        "$pkgdir/usr/share/xdg-desktop-portal/niri-portals.conf"

    # Same routing under riri's own name, for a session branded riri.
    install -Dm644 portal/data/riri-portals.conf \
        "$pkgdir/usr/share/xdg-desktop-portal/riri-portals.conf"

    install -Dm644 portal/UPSTREAM.md \
        "$pkgdir/usr/share/doc/riri/portal-UPSTREAM.md"
    install -Dm644 portal/LICENSE \
        "$pkgdir/usr/share/licenses/riri-portal/LICENSE"
}
