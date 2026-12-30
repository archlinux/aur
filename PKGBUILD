# Maintainer: AkusenArcade <akudesyn@gmail.com>

pkgname=bioma-shell
_tag=v1.0.0-beta.124
pkgver=1.0.0beta124
pkgrel=1
pkgdesc="Desktop shell for niri, Hyprland, Umbriel and Stroma: living surfaces rather than a bar"
arch=('x86_64' 'aarch64')
url="https://github.com/AkusenArcade/Bioma"
license=('GPL-3.0-or-later')
# Everything Bioma draws or runs is a dependency, so the package is the whole
# shell and nothing is left to fetch by hand. What stays optional serves one
# button or one kind of machine: dictation (half a gigabyte of model), the
# company network wizard, online calendars, GameMode, and screen recording,
# whose AUR recorder must build for the package to install at all. The
# compositor is a choice among peers, not a dependency: one of the four
# below is enough, and the greeter runs in whichever is installed.
depends=(
    # The runtime the shell, the lock screen and the greeter run on: at least
    # the version this release was made against, within the same minor series.
    # Never an exact pin: AUR helpers install a rebuilt dependency in its own
    # transaction, and an exact pin on the installed shell refuses it.
    'genoma>=0.1.63'
    'genoma<0.2.0'
    'python'
    # The calendar's recurrences, and the feed addresses it keeps in the
    # keyring (scripts/calendar, secret-tool).
    'python-dateutil'
    'libsecret'
    'glib2'
    'wl-clipboard'
    # The emoji cell draws its emoji in Noto Color Emoji.
    'noto-fonts-emoji'
    'imagemagick'
    'libpipewire'
    'gcc-libs'
    'glibc'
    'util-linux'
    'fontconfig'
    # The two voices (genoma/core/typography.luau): expressive and technical.
    'ttf-ibm-plex'
    'ttf-orbitron'
    # Theme: palettes from the wallpaper, the wallpaper folder picker, and
    # Bioma's own cursors, rendered from SVG in the palette (scripts/cursors).
    # The cursor and icon themes are built per user, in their palette, by the
    # shell's first start, and put on the desktop then (genoma/services/looks.luau).
    'matugen'
    'zenity'
    'librsvg'
    # Drives: removable drives attached, opened and ejected.
    'udisks2'
    # Launcher: files found by name in the home, and opened; sums and
    # conversions answered in the field.
    'fd'
    'libqalculate'
    'xdg-utils'
    # The weather organism: Open-Meteo, through the proxy when one is on.
    'curl'
    # Capture: screenshots, text recognition (capture.ocr_language is eng).
    # Screen recording's wl-screenrec is optional: it is built from the AUR,
    # and when it stopped building against ffmpeg 9.1 (2026-11-23) a hard
    # dependency on it kept Bioma from installing at all.
    'grim'
    'tesseract'
    'tesseract-data-eng'
    # Audio: pw-play for the alarm and the sound effects, pw-record for the
    # microphone.
    'pipewire'
    'pipewire-audio'
    # Connectivity: networks, Bluetooth, printers.
    'networkmanager'
    'bluez'
    'bluez-utils'
    'cups'
    'avahi'
    # System and vitals: backlight, external monitors, battery, power profile
    # (tuned-ppd provides it too), the graphics card.
    'brightnessctl'
    'ddcutil'
    'upower'
    'power-profiles-daemon'
    'pciutils'
    # Timer and alarm notifications.
    'libnotify'
    # niri's portal configuration sends notifications to the gtk backend, and
    # the avatar's file picker goes through the portal.
    'xdg-desktop-portal'
    'xdg-desktop-portal-gtk'
    # Session: the lock screen's fallback (assets/hyprlock), the greeter, and
    # greetd's plain greeter, which asks for the password while there is no
    # copy of Bioma's to run (scripts/greeter-session).
    'hyprlock'
    'greetd'
    'greetd-agreety'
    # The setup's LOGIN and SYSTEM steps: the greeter and the services are
    # changed through pkexec, never by the package itself.
    'polkit'
)
makedepends=('cargo' 'clang')
optdepends=(
    'niri: a compositor Bioma runs on (26.04 or later)'
    'hyprland: a compositor Bioma runs on (0.57 or later)'
    'umbriel: a compositor Bioma runs on (1.0 or later)'
    'stroma: the suite'"'"'s own compositor (AUR; the greeter in it from 0.1.0-beta.2)'
    'rizoma: the suite'"'"'s file manager, and every program'"'"'s Open and Save dialog from the first login (AUR, 1.2.0 or later)'
    'floema: the suite'"'"'s terminal (AUR)'
    'meristema: the suite'"'"'s calculator, which a sum in the launcher goes on in (AUR)'
    'stigma: the suite'"'"'s screenshot editor, which a screenshot'"'"'s notification offers (AUR)'
    'soma-monitor: the suite'"'"'s system monitor, which the vitals cell opens (AUR)'
    'whisper-cpp: dictation, the engine'
    'ggml-vulkan: dictation on the GPU; without it, the CPU'
    'whisper.cpp-model-large-v3-turbo-q5_0: dictation, the model (AUR)'
    'python-evdev: dictation and the emoji cell, pasting into the window'
    'business-network-wizard: company network setup (NTLM proxy, VPN, 802.1X, shares), opened from the connectivity cell'
    'gnome-online-accounts: the calendars of Google, Microsoft, Nextcloud and WebDAV accounts in the clock'
    'gnome-online-accounts-gtk: adding those accounts outside GNOME Settings'
    'gamemode: performance mode, on by itself while a game runs'
    'wl-screenrec: screen recording in the capture cell, on AMD and Intel cards (AUR)'
    'wf-recorder: screen recording in the capture cell, on NVIDIA cards'
)
# libspa builds a small C shim that makepkg's LTO turns into bitcode, which
# Rust's linker cannot resolve (undefined spa_format_parse_libspa_rs).
options=('!lto')
install=bioma-shell.install
# Kept if edited: turning the autostart off belongs in ~/.config/autostart,
# but one switched off here must not come back with the next update.
backup=('etc/xdg/autostart/bioma.desktop')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('afff615873c13641857932f02765a88c4de5d5f52b03aeec8dbe7df2cbb41dea')

_srcdir() {
    printf '%s/Bioma-%s' "$srcdir" "${_tag#v}"
}

prepare() {
    cd "$(_srcdir)/tools/sinestesia-bands"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$(_srcdir)/tools/sinestesia-bands"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$(_srcdir)"

    local share="$pkgdir/usr/share/bioma"
    install -d "$share"

    # What the shell, the lock screen and the greeter read at runtime. The
    # design documents and their media stay in the repository.
    cp -r --no-preserve=ownership \
        assets config genoma scripts \
        "$share/"
    # The release notes: the shell shows the new ones after an update, and
    # their first section is the version it runs (genoma/services/news.luau).
    install -Dm644 CHANGELOG.md "$share/CHANGELOG.md"

    # The spectrum tool is architecture-dependent, so it lives in /usr/lib;
    # the shell looks for it where a build in the repository puts it.
    install -Dm755 tools/sinestesia-bands/target/release/sinestesia-bands \
        "$pkgdir/usr/lib/bioma/sinestesia-bands"
    install -d "$share/tools/sinestesia-bands/target/release"
    ln -s /usr/lib/bioma/sinestesia-bands \
        "$share/tools/sinestesia-bands/target/release/sinestesia-bands"

    # The scripts find the shell through their own path, links resolved.
    install -d "$pkgdir/usr/bin"
    ln -s /usr/share/bioma/scripts/bioma "$pkgdir/usr/bin/bioma"
    ln -s /usr/share/bioma/scripts/install "$pkgdir/usr/bin/bioma-install"
    # Which shell runs, and restarting it: `bioma-shell restart`.
    ln -s /usr/share/bioma/scripts/shell "$pkgdir/usr/bin/bioma-shell"

    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 docs/configuration.md "$pkgdir/usr/share/doc/$pkgname/configuration.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Started at every niri login, so installing the package is enough for
    # the first login to open the setup (OnlyShowIn=niri keeps it out of
    # every other desktop).
    install -Dm644 packaging/system/bioma-autostart.desktop \
        "$pkgdir/etc/xdg/autostart/bioma.desktop"

    # Dictation pastes through a uinput keyboard: the seat's user gets
    # /dev/uinput, as steam-devices gives it for controllers.
    install -Dm644 packaging/system/70-bioma-uinput.rules \
        "$pkgdir/usr/lib/udev/rules.d/70-bioma-uinput.rules"
    install -Dm644 packaging/system/bioma-uinput.conf \
        "$pkgdir/usr/lib/modules-load.d/bioma-uinput.conf"
}
