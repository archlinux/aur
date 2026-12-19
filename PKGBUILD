# Maintainer: Teez <dmedoro13@gmail.com>
pkgname=crux-shell-git
pkgver=0.5.3
pkgrel=1
pkgdesc="A personal QuickShell desktop shell for Hyprland"
arch=('any')
url="https://github.com/teezlabs/crux-shell"
license=('MIT' 'CC-BY-4.0')  # CC-BY-4.0: the bundled Pixora icons
depends=(
  'quickshell'
  'matugen'
  'brightnessctl'
  'wlsunset'
  'cliphist'
  'wl-clipboard'
  'playerctl'
  'networkmanager'
  'bluez'
  'bluez-utils'
  'python'
  'git'
  # without it PipeWire leaves crux with a realtime limit of 0, which every app it launches inherits and can be killed by
  'rtkit'
)
optdepends=(
  'grim: settings-panel/verification screenshots'
  'lm_sensors: CPU temperature in Control Center'
  'wf-recorder: Control Center RECORD action tile'
  'hyprpicker: Control Center COLOR action tile'
  'imagemagick: downscaled thumbnails so the wallpaper browser opens fast'
  'kitty: themed by the wallpaper-driven color pipeline, and the terminal for account passwords'
  'gtk3: themed by the wallpaper-driven color pipeline'
  'gtk4: themed by the wallpaper-driven color pipeline'
  'qt6ct: themed by the wallpaper-driven color pipeline'
  'yazi: themed by the wallpaper-driven color pipeline'
  'btop: themed by the wallpaper-driven color pipeline'
  'starship: themed by the wallpaper-driven color pipeline'
  'vesktop: themed by the wallpaper-driven color pipeline'
  'sddm: crux ships a matching SDDM login theme (not installed by this package — see the crux repos SKILL.md/notes.md for the manual system-wide setup)'
  'greetd: the crux login screen (greeter.qml); see the README'
  'sudo: passwordless DNS-provider switching in the Wifi popup (falls back to a polkit prompt every time without it)'
)
provides=('crux-shell')
conflicts=('crux-shell')
backup=('etc/sudoers.d/crux-dns')
source=("$pkgname::git+https://github.com/teezlabs/crux-shell.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
  cd "$pkgname"

  # Quickshell resolves a named config as
  # <xdg config dir>/quickshell/<name>/shell.qml — installing under
  # /etc/xdg/quickshell/crux makes `qs -c crux` work for every user on
  # the system, not just whoever built the package.
  local dest="$pkgdir/etc/xdg/quickshell/crux"
  install -dm755 "$dest"

  # Every top-level QML module directory has to be listed here. Missing one
  # doesn't fail the build — it fails at runtime, on the user's machine,
  # with `module "qs.<Name>" is not installed`.
  cp -r shell.qml greeter.qml Commons Services Modules Widgets Assets bin plugins "$dest/"

  # The settings panel's Home and About tabs read this, since there's no .git to ask here.
  echo "v$pkgver" > "$dest/version"

  # bin/ holds a couple of Python/bash helper scripts crux shells out to
  # (matugen post-hooks, wallpaper-picker glue) — keep them executable.
  find "$dest/bin" -maxdepth 1 -type f -exec chmod 755 {} \;

  # crux-dns needs to be a bare command on $PATH (WifiPanelContent.qml
  # shells out to it by name, not by Quickshell.shellDir), and its own
  # sudoers rule below is pinned to this exact path — so it's installed
  # to /usr/bin instead of living only under the config dir above.
  rm -f "$dest/bin/crux-dns"
  install -Dm755 bin/crux-dns "$pkgdir/usr/bin/crux-dns"
  # -D would create the directory as 755; the sudo package owns it as 750, and pacman warns on a mismatch.
  install -dm750 "$pkgdir/etc/sudoers.d"
  install -Dm440 packaging/crux-dns.sudoers "$pkgdir/etc/sudoers.d/crux-dns"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # The login screen's greetd and compositor configs. greetd's own /etc/greetd/config.toml is left to the
  # user (it belongs to the greetd package), and the compositor config is read from here so it updates with crux.
  install -Dm644 packaging/greetd/config.toml "$pkgdir/usr/share/crux/greetd/config.toml"
  install -Dm644 packaging/greetd/crux-hyprland.lua "$pkgdir/usr/share/crux/greetd/crux-hyprland.lua"
}
