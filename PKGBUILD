# Maintainer: Jonathan Lahav <j.lahav@gmail.com>

pkgname=owlbox-git
_name=owlbox
pkgver=0.10.0.r0.7205d98
pkgrel=4
pkgdesc="Stacking Wayland compositor based on Openbox, compatible with its config and themes (not Openbox itself; latest commit)"
arch=('x86_64' 'aarch64')
url="https://github.com/SoleSoul/owlbox"
license=('GPL-2.0-or-later')
depends=('wlroots0.20' 'libinput' 'libxkbcommon' 'pixman' 'glib2' 'libxml2'
         'pango' 'cairo' 'librsvg' 'libsfdo' 'xcb-util-wm' 'wayland')
makedepends=('git' 'meson' 'wayland-protocols')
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
provides=('owlbox')
# owlbox's old name, to be removed in March 2027
conflicts=('owlbox' 'owbox' 'owbox-git')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  git describe --long --tags | sed 's/^v//; s/-/.r/; s/-g/./'
}

build() {
  arch-meson "$_name" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  cd "$_name"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_name" README.md CHANGELOG.md docs/*.md
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
