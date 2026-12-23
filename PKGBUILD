# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uq:
# the same files and dependencies, without compiling anything.

pkgname=uq-bin
pkgver=0.3.118
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uq'
pkgdesc='Themeable Hyprland desktop: shell, theme and layout daemon, CLI and base config (prebuilt)'
license=('MIT' 'CC0-1.0')
depends=('uq-hyprland-pin>=0.56.2' 'dbus' 'glib2' 'shared-mime-info' 'gcc-libs' 'quickshell>=0.3.1' 'quickshell<0.4' 'upower' 'systemd' 'noto-fonts-emoji' 'gnome-keyring' 'kirigami' 'qqc2-desktop-style' 'qt6-declarative' 'polkit' 'plasma-integration' 'papirus-icon-theme' 'uq-icons' 'adw-gtk-theme' 'inter-font' 'ttf-jetbrains-mono' 'xdg-desktop-portal-gtk' 'xdg-desktop-portal-hyprland' 'libnotify' 'hyprsunset' 'libxkbcommon' 'xkeyboard-config' 'kio-admin')
optdepends=('qt6ct: Qt apps follow the uQ theme where plasma-integration is not installed' 'kyko: default terminal (SUPER+Return)' 'bibata-cursor-theme: cursor theme used by every uQ theme' 'wireplumber: volume keys and the Sound settings page' 'networkmanager: network status in the shell and the Network settings page' 'scdr: CPU priorities for the focused app and builds (enable scdr-session; uQ starts it)' 'tailscale: exit-node and VPN status in the shell' 'bluez: Bluetooth status in the shell and the Bluetooth settings page' 'cups: the Printers settings page' 'power-profiles-daemon: power profile switching' 'hyprlock: fallback lock for the SUPER+CTRL+L recovery bind' 'noti-fi: notification backend' 'fprintd: fingerprint unlock' 'crum-bs: uninstall apps with their leftovers and clean up storage' 'xzram: the Memory and swap page in Settings' 'scale_tail: the Tailscale page and quick-settings tile' 'reelo: the default media player, themed like uQ, with the Media player page' 'udisks2: open, format and eject drives in file managers, and warn when a drive is failing' 'ntfsprogs: format, rename and check Windows (NTFS) drives' 'exfatprogs: format, rename and check exFAT drives (USB sticks, SD cards)' 'dosfstools: format, rename and check FAT32 drives' 'uqportal: uQ-themed file picker and Open with dialog for Firefox, Brave, Electron and Flatpak apps' 'greetd: the uQ login screen (run0 uqctl greeter enable)' 'uq-wallpapers: the uQ wallpaper collection (CC0), with time-of-day and season slideshows' 'networkmanager-openvpn: OpenVPN connections on the Network settings page' 'sound-theme-freedesktop: sounds for names uQ'\''s own sound packs leave out' 'libcanberra: event sounds in GTK and other apps that follow the sound theme' 'xorg-xrandr: tells X11 apps which display is the main one' 'grim: screenshots (Print)' 'ddcutil: the brightness of desktop monitors (Settings, Displays)' 'hyprpicker: picking a colour from the screen' 'noise-suppression-for-voice: Clear voice, background noise out of the microphone (Settings, Sound)' 'tesseract: copy text from the screen (SUPER+SHIFT+T), with tesseract-data-eng or your language' 'slurp: pick an area for a screenshot when the uQ shell is not running' 'gpu-screen-recorder: screen recording (Shift+Print)' 'wf-recorder: screen recording where gpu-screen-recorder is not installed' 'ffmpeg: a still of each screen recording in its preview' 'wl-clipboard: copy screenshots to the clipboard (Copy in the preview)' 'uqview: Mark up and Open in the screenshot preview; the image and PDF viewer' 'uqword: the text editor and notes, themed like uQ, with the Text editor page' 'uqtasks: the task manager the system monitor opens, with the Task manager page' 'uqexec: Windows programs installed and run in their own sandbox, with the Windows apps page')
provides=("uq=$pkgver")
conflicts=('uq' 'bindle<0.1.47' 'kyko<1.3.3' 'oysterav<0.5.0' 'uqbit<0.6.1' 'uqview<0.1.6')
backup=('etc/pam.d/uq-greetd' 'etc/pam.d/uq-greeter' 'etc/pam.d/uq-lock' 'etc/pam.d/uq-lock-fingerprint' 'etc/uq/greetd.toml' 'etc/uq/greeter.toml')
install='uq-bin.install'
options=('!strip' '!debug')
source=('uq-0.3.118-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uq/releases/download/v0.3.118/uq-0.3.118-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('e4885d94ce020eff425bf5482b028583a7f92d8cfd94dbc9b52a2ad403303fcc')

package() {
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uq" ] || mv "$pkgdir/usr/share/licenses/uq" "$pkgdir/usr/share/licenses/uq-bin"
}
