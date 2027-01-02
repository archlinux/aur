# Maintainer: Jonathan Lahav <j.lahav@gmail.com>

pkgname=owlbox
pkgver=0.13.0
pkgrel=3
pkgdesc="Stacking Wayland compositor based on Openbox, compatible with its config and themes (not Openbox itself)"
arch=('x86_64' 'aarch64')
url="https://github.com/SoleSoul/owlbox"
license=('GPL-2.0-or-later')
depends=('wlroots0.20' 'libinput' 'libxkbcommon' 'pixman' 'glib2' 'libxml2'
         'pango' 'cairo' 'librsvg' 'libsfdo' 'xcb-util-wm' 'wayland')
makedepends=('meson' 'wayland-protocols')
checkdepends=('foot' 'grim' 'python-cairo' 'python-gobject')
optdepends=('python-gobject: Owlbox Settings'
            'gtk4: Owlbox Settings'
            'foot: a terminal emulator (or any other, set TERMINAL)'
            'fuzzel: the launcher tapping Super shows'
            'waybar: the panels (see /usr/share/owlbox/examples)'
            "otf-font-awesome: the icons in Owlbox's Waybar, Fuzzel and swaync configurations"
            'swaybg: a wallpaper'
            'mako: notifications (or swaync, dunst)'
            'libnotify: the volume, brightness and screenshot notifications'
            'thunar: a file manager (or any other)'
            'swaylock: locking the screen'
            'polkit-gnome: password prompts for administrator actions'
            'grim: screenshots (Print Screen)'
            'slurp: screenshots of an area'
            'wl-clipboard: screenshots copied to the clipboard'
            'wl-clip-persist: keeping copied text after its program closes'
            "libpulse: the volume keys and Owlbox Settings' Sound page (pactl)"
            'playerctl: the media keys'
            "brightnessctl: the brightness keys (a laptop's screen)"
            'ddcutil: the brightness of external monitors'
            'xorg-xwayland: X applications'
            'xdg-desktop-portal-wlr: screenshots and screen sharing'
            'wireplumber: screen sharing (connects the streams)'
            'xdg-desktop-portal-gtk: file choosers and other portals'
            'fcitx5: input methods')
backup=('etc/xdg/owlbox/rc.xml' 'etc/xdg/owlbox/menu.xml'
        'etc/xdg/owlbox/autostart' 'etc/xdg/owlbox/environment')
# owlbox's old name, to be removed in March 2027
conflicts=('owbox' 'owbox-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4deedd1c66793e8b3b7e0f21288e1828747944525cae468ccb1af19e6ae931f8')

build() {
  arch-meson "$pkgname-$pkgver" "$pkgname-$pkgver/build"
  meson compile -C "$pkgname-$pkgver/build"
}

check() {
  cd "$pkgname-$pkgver"
  # the smoke test runs owlbox on the headless backend
  export XDG_RUNTIME_DIR="$(mktemp -d)"
  chmod 700 "$XDG_RUNTIME_DIR"
  tests/smoke.py
}

package() {
  cd "$pkgname-$pkgver"
  meson install -C build --destdir "$pkgdir"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md docs/*.md
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
