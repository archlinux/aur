# Maintainer: eDEX-OS <edex-de@github.com>
pkgname=edex-de
pkgver=4.15.3
pkgrel=1
pkgdesc="eDEX-DE — sci-fi desktop shell for Hyprland (Rust + wgpu); installs as a session next to your desktop"
arch=('x86_64')
url="https://github.com/eDEX-OS/eDEX-DE"
license=('GPL-3.0-only' 'AGPL-3.0-or-later')
depends=(
    'hyprland>=0.55'
    'libxkbcommon'
    'wayland'
    'vulkan-icd-loader'
    'dbus'
    'polkit'
    'hyprpolkitagent'
    'hyprlock'
    'hypridle'
    'hyprsunset'
    'qt6ct'
    'papirus-icon-theme'
    'adw-gtk-theme'
    'xdg-desktop-portal-hyprland'
    'xdg-desktop-portal-gtk'
    'pipewire'
    'wireplumber'
    'networkmanager'
    'bluez-utils'
    'upower'
    'brightnessctl'
    'ttf-jetbrains-mono-nerd'
    'kitty'
    'ranger'
    'wl-clipboard'
    'xdg-utils'
    'wtype'
    'cliphist'
    'grim'
    'slurp'
    'playerctl'
    'libnotify'
    'tor'
    'nftables'
    'acl'
)
makedepends=('rust' 'cargo' 'git' 'librsvg' 'pkgconf' 'vulkan-headers' 'cmake' 'clang' 'go')
optdepends=(
    'tailscale: Tailscale controls in the privacy panel'
    'lyrebird: obfs4 bridges'
    'snowflake-pt-client: Snowflake bridges'
    'fprintd: fingerprint enrolment and login'
    'sqlite: Wispr Flow results in the eDEX bubble'
    'power-profiles-daemon: power profiles'
    'accountsservice: user account editing'
    'pavucontrol: advanced audio mixer'
    'dolphin: file manager for SUPER+E (ranger is used when missing)'
    'xdg-desktop-portal-kde: KDE file picker in the eDEX session'
    'nvidia-prime: run chosen apps on the NVIDIA GPU (hybrid laptops)'
    'greetd: the eDEX login screen (optional; any display manager works)'
    'greetd-tuigreet: text fallback for the eDEX login screen'
    'cage: kiosk compositor that runs the eDEX login screen'
    'avahi: eDEX Link finds the phone on any local network (mDNS)'
    'bluez: eDEX Link over Bluetooth'
    'gpu-screen-recorder: screen recording (quick toggle, SUPER+SHIFT+R)'
    'wf-recorder: screen recording when gpu-screen-recorder is missing'
    'jq: window screenshots shared with Aetheris'
    'inter-font: the Modern preset UI font'
    'brave-bin: Brave follows the eDEX theme (edex-de brave-setup)'
    'webkit2gtk-4.1: eDEX Link Google sign-in window (texts pairing)'
    'python: eDEX Link Google sign-in window (texts pairing)'
    'python-gobject: eDEX Link Google sign-in window (texts pairing)'
    'wireguard-tools: create WireGuard tunnels in the privacy panel'
    'libpulse: eDEX Link "find my laptop" ring (paplay)'
)
# aws-lc-sys (rustls crypto) builds C code; makepkg's LTO flags break linking it.
options=('!lto')
install=edex-de.install
backup=('etc/edex-greeter/greeter.toml')
source=("$pkgname-$pkgver.tar.gz::https://github.com/eDEX-OS/eDEX-DE/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('58e1d224a77ee865cd19927515606f81da69f1f24a712a6398d687e66439924c')

build() {
    cd "eDEX-DE-${pkgver}"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo build --release --locked --workspace --bins
    assets/make-assets.sh assets/generated
    # eDEX Link's Google Messages helper (libgm, AGPL-3.0, a separate program).
    export GOPATH="$srcdir/go" GOMODCACHE="$srcdir/go/mod" GOFLAGS="-modcacherw" CGO_ENABLED=0
    link-gm/build.sh "$srcdir/edex-link-gm"
}

check() {
    cd "eDEX-DE-${pkgver}"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo test --release --locked --workspace
}

package() {
    cd "eDEX-DE-${pkgver}"
    install -Dm755 target/release/edex-de "$pkgdir/usr/bin/edex-de"
    install -Dm755 target/release/edex-greeter "$pkgdir/usr/bin/edex-greeter"
    install -Dm755 packaging/session/edex-session "$pkgdir/usr/bin/edex-session"
    install -Dm755 packaging/greetd/edex-greeter-session "$pkgdir/usr/bin/edex-greeter-session"
    install -Dm644 packaging/session/edex-de.desktop "$pkgdir/usr/share/wayland-sessions/edex-de.desktop"
    install -Dm644 -t "$pkgdir/usr/share/applications" packaging/applications/*.desktop
    install -Dm644 packaging/session/edex-de-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/edex-de-portals.conf"
    install -Dm644 packaging/systemd/edex-de.service "$pkgdir/usr/lib/systemd/user/edex-de.service"
    # Brave follows the eDEX theme: the new tab extension (packed per user by
    # `edex-de brave-setup`) and the optional root bridge for Brave's theme-colour policy.
    install -Dm644 -t "$pkgdir/usr/share/edex-de/brave/extension" share/brave/extension/*
    install -Dm644 packaging/tmpfiles/edex-de-brave.conf "$pkgdir/usr/lib/tmpfiles.d/edex-de-brave.conf"
    install -Dm644 -t "$pkgdir/usr/lib/systemd/system" packaging/systemd/edex-brave-policy.path packaging/systemd/edex-brave-policy.service
    # Only for the optional eDEX login screen (needs the greeter user from greetd).
    install -Dm644 packaging/tmpfiles/edex-greeter.conf "$pkgdir/usr/share/edex-de/greetd/edex-greeter.tmpfiles"
    install -Dm644 packaging/polkit/50-edex-greeter-power.rules "$pkgdir/usr/share/polkit-1/rules.d/50-edex-greeter-power.rules"
    install -Dm644 packaging/greeter/greeter.toml "$pkgdir/etc/edex-greeter/greeter.toml"
    install -Dm644 packaging/greetd/config.toml "$pkgdir/usr/share/edex-de/greetd/config.toml"
    install -dm755 "$pkgdir/usr/share/edex-de/themes" "$pkgdir/usr/share/edex-de/hypr" \
        "$pkgdir/usr/share/edex-de/backgrounds" "$pkgdir/usr/share/edex-de/skel"
    install -m644 themes/*.toml "$pkgdir/usr/share/edex-de/themes/"
    cp -r share/hypr/. "$pkgdir/usr/share/edex-de/hypr/"
    install -Dm644 -t "$pkgdir/usr/share/edex-de/presets" share/presets/*.toml
    install -m644 share/skel/hyprland.lua "$pkgdir/usr/share/edex-de/skel/hyprland.lua"
    install -m644 assets/generated/backgrounds/*.png "$pkgdir/usr/share/edex-de/backgrounds/"
    for s in 32 48 64 128 256 512; do
        install -Dm644 "assets/generated/icons/edex-de-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/edex-de.png"
    done
    install -Dm644 assets/logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/edex-de.svg"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 docs/architecture.md "$pkgdir/usr/share/doc/$pkgname/architecture.md"
    install -Dm644 docs/ipc.md "$pkgdir/usr/share/doc/$pkgname/ipc.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    # eDEX Link: the daemon, its CLI and user unit (enabled from Settings → Bluetooth), the
    # Google Messages helper (AGPL-3.0; source in link-gm/) and the protocol.
    install -Dm755 -t "$pkgdir/usr/bin" target/release/edex-linkd target/release/edex-link
    install -Dm644 packaging/systemd/edex-linkd.service "$pkgdir/usr/lib/systemd/user/edex-linkd.service"
    install -Dm755 "$srcdir/edex-link-gm" "$pkgdir/usr/lib/edex-de/edex-link-gm"
    install -Dm755 link-gm/edex-link-signin "$pkgdir/usr/lib/edex-de/edex-link-signin"
    install -Dm644 link-gm/botguard.js "$pkgdir/usr/lib/edex-de/botguard.js"
    install -Dm644 link-gm/LICENSE "$pkgdir/usr/share/licenses/$pkgname/edex-link-gm-AGPL-3.0"
    install -Dm644 docs/link/PROTOCOL.md "$pkgdir/usr/share/doc/$pkgname/link-protocol.md"
    # Tor modes: eDEX's own tor instance, the mode/bridge helpers (pkexec, polkit rule for wheel)
    # and the transparent-mode firewall template.
    install -Dm755 -t "$pkgdir/usr/bin" packaging/tor/edex-tor-mode packaging/tor/edex-tor-bridges
    install -Dm644 -t "$pkgdir/usr/share/edex-de/tor" packaging/tor/torrc packaging/tor/transparent.nft packaging/tor/snowflake-bridges.conf
    install -Dm644 -t "$pkgdir/usr/lib/systemd/system" packaging/tor/edex-tor.service packaging/tor/edex-tor-mode.service
    install -Dm644 packaging/tor/edex-de-tor.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/edex-de-tor.conf"
    install -Dm644 packaging/tor/50-edex-de-tor.rules "$pkgdir/usr/share/polkit-1/rules.d/50-edex-de-tor.rules"
}
