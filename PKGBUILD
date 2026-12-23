# Maintainer: asafelobotomy
# Builds from the tagged GitHub Release's source tarball (the AUR package). To build this
# checkout instead, run scripts/build-local-pkg.sh (it swaps the source for `git archive HEAD`).
# pkgver is the Cargo.toml version with '-rc.N' written 'rcN' (pacman forbids '-');
# scripts/bump-version.sh keeps them in step.
pkgname=uq
pkgver=0.3.117
pkgrel=1
_tag=${pkgver/rc/-rc.}
# The uq-hyprland-pin this release's config/hypr/base.lua is tested with: equal to
# packaging/uq-hyprland-pin's pkgver (tests/shell/version_test.sh checks). A versioned dependency
# keeps an updated uq from installing beside an older pin that allows a Hyprland it doesn't support.
_pin=0.56.2
pkgdesc="Themeable Hyprland desktop: shell, theme and layout daemon, CLI and base config"
arch=(x86_64)
url="https://github.com/asafelobotomy/uq"
license=(MIT CC0-1.0)
depends=("uq-hyprland-pin>=$_pin" dbus glib2 shared-mime-info gcc-libs 'quickshell>=0.3.1' 'quickshell<0.4' upower systemd noto-fonts-emoji gnome-keyring
  kirigami qqc2-desktop-style qt6-declarative polkit
  plasma-integration papirus-icon-theme uq-icons adw-gtk-theme inter-font ttf-jetbrains-mono
  xdg-desktop-portal-gtk xdg-desktop-portal-hyprland libnotify hyprsunset libxkbcommon xkeyboard-config
  kio-admin)
install=uq.install
makedepends=(cargo cmake qt6-base qt6-declarative)
checkdepends=(lua qt6-declarative)
optdepends=(
  'qt6ct: Qt apps follow the uQ theme where plasma-integration is not installed'
  'kyko: default terminal (SUPER+Return)'
  'bibata-cursor-theme: cursor theme used by every uQ theme'
  'wireplumber: volume keys and the Sound settings page'
  'networkmanager: network status in the shell and the Network settings page'
  'scdr: CPU priorities for the focused app and builds (enable scdr-session; uQ starts it)'
  'tailscale: exit-node and VPN status in the shell'
  'bluez: Bluetooth status in the shell and the Bluetooth settings page'
  'cups: the Printers settings page'
  'power-profiles-daemon: power profile switching'
  'hyprlock: fallback lock for the SUPER+CTRL+L recovery bind'
  'noti-fi: notification backend'
  'fprintd: fingerprint unlock'
  'crum-bs: uninstall apps with their leftovers and clean up storage'
  'xzram: the Memory and swap page in Settings'
  'scale_tail: the Tailscale page and quick-settings tile'
  'reelo: the default media player, themed like uQ, with the Media player page'
  'udisks2: open, format and eject drives in file managers, and warn when a drive is failing'
  'ntfsprogs: format, rename and check Windows (NTFS) drives'
  'exfatprogs: format, rename and check exFAT drives (USB sticks, SD cards)'
  'dosfstools: format, rename and check FAT32 drives'
  'uqportal: uQ-themed file picker and Open with dialog for Firefox, Brave, Electron and Flatpak apps'
  'greetd: the uQ login screen (run0 uqctl greeter enable)'
  'uq-wallpapers: the uQ wallpaper collection (CC0), with time-of-day and season slideshows'
  'networkmanager-openvpn: OpenVPN connections on the Network settings page'
  'sound-theme-freedesktop: sounds for names uQ'"'"'s own sound packs leave out'
  'libcanberra: event sounds in GTK and other apps that follow the sound theme'
  'xorg-xrandr: tells X11 apps which display is the main one'
  'grim: screenshots (Print)'
  'ddcutil: the brightness of desktop monitors (Settings, Displays)'
  'hyprpicker: picking a colour from the screen'
  'noise-suppression-for-voice: Clear voice, background noise out of the microphone (Settings, Sound)'
  'tesseract: copy text from the screen (SUPER+SHIFT+T), with tesseract-data-eng or your language'
  'slurp: pick an area for a screenshot when the uQ shell is not running'
  'gpu-screen-recorder: screen recording (Shift+Print)'
  'wf-recorder: screen recording where gpu-screen-recorder is not installed'
  'ffmpeg: a still of each screen recording in its preview'
  'wl-clipboard: copy screenshots to the clipboard (Copy in the preview)'
  'uqview: Mark up and Open in the screenshot preview; the image and PDF viewer'
  'uqword: the text editor and notes, themed like uQ, with the Text editor page'
  'uqtasks: the task manager the system monitor opens, with the Task manager page'
  'uqexec: Windows programs installed and run in their own sandbox, with the Windows apps page'
)
# Keep !lto: rustc links with lld, and makepkg's LTO flags make the cxx-qt C++ objects unreadable to it.
options=(!lto)
backup=(etc/pam.d/uq-greetd etc/pam.d/uq-greeter etc/pam.d/uq-lock etc/pam.d/uq-lock-fingerprint etc/uq/greetd.toml etc/uq/greeter.toml)
# The release asset, not GitHub's /archive/ tarball: that one is generated on demand and its bytes
# (so its checksum) can change. The release workflow uploads exactly this file and prints its sum.
source=("$pkgname-$_tag.tar.gz::$url/releases/download/v$_tag/$pkgname-$_tag.tar.gz")
# The release asset's sha256 for this tag; update it with pkgver at each release (docs/releasing.md).
sha256sums=('46aaabe91f5b411492b9dbf9db1fc8ef6641e10653bcb84ac51ca0500e1261a9')

conflicts+=('bindle<0.1.47' 'kyko<1.3.3' 'oysterav<0.5.0' 'uqbit<0.6.1' 'uqview<0.1.6')  # uq-compat: from uQ's compat/family.toml

prepare() {
  cd "$srcdir/$pkgname-$_tag"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/$pkgname-$_tag"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p uqd -p uqctl -p uqlip -p uqpad -p uq-settings -p uq-settings-helper
  # uQ's Qt Widgets style (native/uq-qstyle), a Qt plugin.
  cmake -S native/uq-qstyle -B target/uq-qstyle -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build target/uq-qstyle
}

# The full suite (cargo plus ~950 QML tests, about a minute) runs in CI before every tag, so builds
# skip it unless asked: UQ_CHECK=1 makepkg ... (makepkg has no per-PKGBUILD '!check' option).
check() {
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
  cd "$srcdir/$pkgname-$_tag"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
  # Shell checks, when the tools are present (qs and qmltestrunner ship with quickshell and Qt).
  scripts/lint-shell.sh
  scripts/lint-settings.sh
  local qmltest=/usr/lib/qt6/bin/qmltestrunner
  [ -x "$qmltest" ] || qmltest=$(command -v qmltestrunner || true)
  if [ -n "$qmltest" ]; then
    QT_QPA_PLATFORM=offscreen "$qmltest" -import shell -input tests/qml
    QT_QPA_PLATFORM=offscreen "$qmltest" -import apps/uq-settings/qml -input tests/settings-qml
  fi
}

package() {
  cd "$srcdir/$pkgname-$_tag"
  install -Dm755 target/release/uqd "$pkgdir/usr/bin/uqd"
  DESTDIR="$pkgdir" cmake --install target/uq-qstyle
  install -Dm755 target/release/uqctl "$pkgdir/usr/bin/uqctl"
  install -Dm755 target/release/uqlip "$pkgdir/usr/bin/uqlip"
  install -Dm755 target/release/uqpad "$pkgdir/usr/bin/uqpad"
  install -Dm755 scripts/uq-dev "$pkgdir/usr/bin/uq-dev"
  # The uQ session entry: runs `uqctl setup` on first login, then Hyprland.
  install -Dm755 packaging/uq-session "$pkgdir/usr/bin/uq-session"
  install -Dm755 packaging/uq-screenshot "$pkgdir/usr/bin/uq-screenshot"
  install -Dm755 packaging/uq-record "$pkgdir/usr/bin/uq-record"
  install -Dm644 packaging/org.uq.Screenshot.desktop "$pkgdir/usr/share/applications/org.uq.Screenshot.desktop"
  # Dolphin's "Set as wallpaper" on pictures (kyko, oysterAV and crumbs ship their own entries).
  install -Dm644 packaging/kio/uq-set-wallpaper.desktop "$pkgdir/usr/share/kio/servicemenus/uq-set-wallpaper.desktop"
  install -Dm644 packaging/uq.desktop "$pkgdir/usr/share/wayland-sessions/uq.desktop"
  install -Dm644 config/hypr/base.lua "$pkgdir/usr/share/uq/hypr/base.lua"
  # Hyprland for start-hyprland: uQ's recovery in place of Hyprland's safe mode after a crash.
  install -Dm755 packaging/uq-hyprland "$pkgdir/usr/lib/uq/uq-hyprland"
  install -Dm644 config/pipewire/clear-voice.conf "$pkgdir/usr/share/uq/pipewire/clear-voice.conf"
  install -Dm644 config/hypr/recovery.lua "$pkgdir/usr/share/uq/hypr/recovery.lua"
  install -dm755 "$pkgdir/usr/share/uq"
  cp -r --no-preserve=ownership themes templates "$pkgdir/usr/share/uq/"
  # templates/ also holds the integration templates (widget, settings page, provider) as
  # reference copies; never a build of the provider example.
  rm -rf "$pkgdir/usr/share/uq/templates/provider/target" \
    "$pkgdir/usr/share/uq/templates/provider/Cargo.lock" \
    "$pkgdir/usr/share/uq/templates/provider/.gitignore"
  # uQ's sound packs (freedesktop sound themes; many names are symlinks to a shared sound).
  install -dm755 "$pkgdir/usr/share/sounds"
  cp -a --no-preserve=ownership sounds/uq sounds/uq-* "$pkgdir/usr/share/sounds/"
  install -Dm644 sounds/CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/SOUNDS.md"
  # Every theme variant's tokens.json, rendered by uqd's renderer, for the greeter (it never reads
  # a home directory). The themes loader skips this rendered/ directory.
  target/release/uqctl render-themes --themes themes --templates templates \
    "$pkgdir/usr/share/uq/themes/rendered"
  # The whole shell tree (QML, shell/core/qmldir, logic/*.js).
  find shell -type f -exec install -Dm644 {} "$pkgdir/usr/share/uq/{}" \;
  # The lock instance (its own Quickshell config). lock/core, lock/logic and lock/auth are
  # symlinks to the shell's: Quickshell only imports from inside the config directory.
  find lock -type f -exec install -Dm644 {} "$pkgdir/usr/share/uq/{}" \;
  ln -s ../shell/core "$pkgdir/usr/share/uq/lock/core"
  ln -s ../shell/logic "$pkgdir/usr/share/uq/lock/logic"
  ln -s ../shell/auth "$pkgdir/usr/share/uq/lock/auth"
  # The login screen (its own Quickshell config, run by greetd through uq-greeter-session).
  find greeter -type f -exec install -Dm644 {} "$pkgdir/usr/share/uq/{}" \;
  for d in core logic auth; do ln -s "../shell/$d" "$pkgdir/usr/share/uq/greeter/$d"; done
  install -Dm755 packaging/uq-greeter-session "$pkgdir/usr/lib/uq/uq-greeter-session"
  install -Dm644 packaging/greeter/greetd.toml "$pkgdir/etc/uq/greetd.toml"
  install -Dm644 packaging/greeter/greeter.toml "$pkgdir/etc/uq/greeter.toml"
  install -Dm644 packaging/greeter/greetd-uq.conf "$pkgdir/usr/lib/systemd/system/greetd.service.d/uq.conf"
  install -Dm644 packaging/tmpfiles/uq-greeter.conf "$pkgdir/usr/lib/tmpfiles.d/uq-greeter.conf"
  # The user that folder belongs to, for a system without greetd (which makes the same user).
  install -Dm644 packaging/sysusers/uq-greeter.conf "$pkgdir/usr/lib/sysusers.d/uq-greeter.conf"
  # The greeter user gets no PipeWire, WirePlumber or portals (it plays no sound and opens no files).
  for u in pipewire.socket pipewire.service pipewire-pulse.socket pipewire-pulse.service \
      wireplumber.service xdg-desktop-portal.service xdg-desktop-portal-gtk.service \
      xdg-desktop-portal-hyprland.service xdg-document-portal.service xdg-permission-store.service; do
    install -Dm644 packaging/greeter/not-for-greeter.conf \
      "$pkgdir/usr/lib/systemd/user/$u.d/uq-not-for-greeter.conf"
  done
  # The boot and shutdown banner (off until enabled: systemctl enable uq-banner-boot uq-banner-shutdown).
  install -Dm755 packaging/banner/uq-banner "$pkgdir/usr/lib/uq/uq-banner"
  install -Dm644 packaging/banner/uq-banner-boot.service "$pkgdir/usr/lib/systemd/system/uq-banner-boot.service"
  install -Dm644 packaging/banner/uq-banner-shutdown.service "$pkgdir/usr/lib/systemd/system/uq-banner-shutdown.service"
  # The boot splash ("Framed"): uQ's Plymouth theme, drawn by root from your theme and uQ
  # wallpaper (uq-boot-splash.path watches /etc/uq/boot-splash.conf). Plymouth itself, the
  # initramfs hook and the quiet kernel line come from Bindle's boot-splash module.
  install -Dm644 splash/Render.qml "$pkgdir/usr/share/uq/splash/Render.qml"
  install -Dm644 splash/uq.script "$pkgdir/usr/share/uq/splash/uq.script"
  install -Dm644 splash/uq.plymouth "$pkgdir/usr/share/plymouth/themes/uq/uq.plymouth"
  install -Dm755 packaging/splash/uq-boot-splash "$pkgdir/usr/lib/uq/uq-boot-splash"
  install -Dm644 packaging/splash/uq-boot-splash.path "$pkgdir/usr/lib/systemd/system/uq-boot-splash.path"
  install -Dm644 packaging/splash/uq-boot-splash.service "$pkgdir/usr/lib/systemd/system/uq-boot-splash.service"
  # ROM and retro-platform file types: names, extensions and icons for file managers and xdg-open.
  # pacman's shared-mime-info and icon-cache hooks refresh the databases after the install.
  install -Dm644 packaging/mime/uq-roms.xml "$pkgdir/usr/share/mime/packages/uq-roms.xml"
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes" packaging/mime/icons/*.svg
  install -Dm755 target/release/uq-settings "$pkgdir/usr/bin/uq-settings"
  install -Dm644 packaging/org.uq.Settings.desktop "$pkgdir/usr/share/applications/org.uq.Settings.desktop"
  install -Dm644 packaging/dbus/org.uq.Settings1.service "$pkgdir/usr/share/dbus-1/services/org.uq.Settings1.service"
  # uqd's Background portal backend: apps asking to start at login or run in the background.
  install -Dm644 packaging/portal/uqd.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/uqd.portal"
  # Which backend serves each portal in a uQ session (XDG_CURRENT_DESKTOP=uQ:Hyprland).
  install -Dm644 packaging/portal/uq-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/uq-portals.conf"
  install -Dm644 packaging/dbus/org.freedesktop.impl.portal.desktop.uqd.service \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.uqd.service"
  # uq-settings-helper: uQ's only root-side code. D-Bus-activated on the system bus, hardened
  # by its systemd unit, and every method checks its own polkit action before it writes.
  install -Dm755 target/release/uq-settings-helper "$pkgdir/usr/lib/uq/uq-settings-helper"
  install -Dm644 packaging/dbus/org.uq.SettingsHelper1.service "$pkgdir/usr/share/dbus-1/system-services/org.uq.SettingsHelper1.service"
  install -Dm644 packaging/dbus/org.uq.SettingsHelper1.conf "$pkgdir/usr/share/dbus-1/system.d/org.uq.SettingsHelper1.conf"
  install -Dm644 packaging/uq-settings-helper.service "$pkgdir/usr/lib/systemd/system/uq-settings-helper.service"
  install -Dm644 packaging/polkit/org.uq.settings.policy "$pkgdir/usr/share/polkit-1/actions/org.uq.settings.policy"
  install -Dm644 packaging/polkit/49-uq-greeter-theme.rules "$pkgdir/usr/share/polkit-1/rules.d/49-uq-greeter-theme.rules"
  install -Dm644 packaging/udev/90-uq-drives.rules "$pkgdir/usr/lib/udev/rules.d/90-uq-drives.rules"
  # The helper's unit makes these writable only if they exist.
  install -dm755 "$pkgdir/etc/uq" "$pkgdir/etc/systemd/logind.conf.d"
  # Plugin settings pages are read from here (one directory per page); uQ ships only uqlip's.
  install -dm755 "$pkgdir/usr/share/uq/settings/pages"
  # uqlip's own page (the clipboard history).
  install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/uqlip" uq/pages/uqlip/*
  # uqpad's own page (game controllers and the on-screen keyboard).
  install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/uqpad" uq/pages/uqpad/*
  install -Dm644 packaging/uqd.service "$pkgdir/usr/lib/systemd/user/uqd.service"
  install -Dm644 packaging/uq-shell.service "$pkgdir/usr/lib/systemd/user/uq-shell.service"
  install -Dm644 packaging/uqlip.service "$pkgdir/usr/lib/systemd/user/uqlip.service"
  install -Dm644 packaging/uqpad.service "$pkgdir/usr/lib/systemd/user/uqpad.service"
  install -Dm644 packaging/uq-clear-voice.service "$pkgdir/usr/lib/systemd/user/uq-clear-voice.service"
  install -Dm644 packaging/uq-lock.service "$pkgdir/usr/lib/systemd/user/uq-lock.service"
  install -Dm644 packaging/uq-lock-guard.service "$pkgdir/usr/lib/systemd/user/uq-lock-guard.service"
  install -Dm755 packaging/uq-lock-run "$pkgdir/usr/lib/uq/uq-lock-run"
  install -Dm644 packaging/pam/uq-greetd "$pkgdir/etc/pam.d/uq-greetd"
  install -Dm644 packaging/pam/uq-greeter "$pkgdir/etc/pam.d/uq-greeter"
  install -Dm644 packaging/pam/uq-lock "$pkgdir/etc/pam.d/uq-lock"
  install -Dm644 packaging/pam/uq-lock-fingerprint "$pkgdir/etc/pam.d/uq-lock-fingerprint"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 themes/CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/THEME-CREDITS.md"
}
