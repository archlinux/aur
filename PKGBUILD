# Maintainer: Noctalia Team <team@noctalia.dev>

pkgname=pollen-git
_repo=pollen
pkgver=0.1.0.r1102.g6e0cd62d3
pkgrel=5
pkgdesc="A Linux desktop that's easy to learn and yours to shape"
arch=('x86_64' 'aarch64')
url='https://github.com/noctalia-dev/pollen'
license=('MIT')
options=('!debug')
depends=(
  'acl' 'adwaita-icon-theme' 'bash' 'cairo' 'curl' 'dbus' 'dconf' 'fontconfig' 'freetype2'
  'glib2' 'glibc' 'gsettings-desktop-schemas' 'gvfs' 'harfbuzz' 'hicolor-icon-theme'
  'jemalloc' 'lcms2' 'libarchive' 'libassuan' 'libdisplay-info' 'libdrm' 'libei' 'libgcc'
  'libglvnd' 'libgpg-error' 'libical' 'libinput' 'libjxl' 'libpipewire' 'libpng'
  'libqalculate' 'librsvg' 'libsecret' 'libsndfile' 'libsodium' 'libstdc++' 'libwebp'
  'libwireplumber' 'libxcb' 'libxcrypt' 'libxcursor' 'libxkbcommon' 'libxml2' 'md4c' 'mesa'
  'pam' 'pango' 'pipewire' 'pixman' 'polkit' 'sdbus-cpp' 'shared-mime-info' 'systemd-libs'
  'tomlplusplus' 'ttf-font' 'udisks2' 'wayland' 'wireplumber' 'wlroots0.20' 'xcb-util-wm'
  'xdg-desktop-portal' 'xdg-desktop-portal-gtk' 'xorg-xwayland' 'xz'
)
makedepends=('git' 'meson' 'nlohmann-json' 'stb' 'wayland-protocols')
optdepends=(
  'kitty: terminal opened by the default shortcut'
  'accountsservice: manage user accounts in Settings'
  'gnome-keyring: unlock GNOME Keyring at login'
  'kwallet-pam: unlock KDE Wallet at login'
  'oo7: unlock the oo7 keyring at login'
  'bluez: Bluetooth'
  'networkmanager: network controls'
  'power-profiles-daemon: power profiles'
  'upower: battery status'
  'ddcutil: brightness of external displays'
  'gpu-screen-recorder: screen recording'
  'xdg-terminal-exec: choose the default terminal'
  'libheif: HEIF and AVIF images'
  'ffmpeg: video and audio thumbnails and metadata'
  'ffmpegthumbnailer: filmstrip edges on video thumbnails'
  'poppler: PDF thumbnails and metadata'
  'bat: syntax highlighting in text previews'
  'bubblewrap: sandbox for installed thumbnailers'
  '7zip: encrypted 7z archives'
  'glib-networking: secure WebDAV'
  'gvfs-smb: SMB network locations'
  'gvfs-dnssd: network discovery'
  'gvfs-mtp: phones and media devices'
)
provides=('umbriel' 'luciole' 'pinentry-pollen' 'pollen-calc' 'xdg-desktop-portal-umbriel' 'xdg-desktop-portal-impl')
backup=('etc/pam.d/pollen-login' 'etc/pam.d/pollen-login-greeter')
conflicts=('umbriel' 'luciole' 'pinentry-pollen' 'pollen-calc' 'xdg-desktop-portal-umbriel')

source=("$_repo::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$_repo"
  local version
  version="$(<VERSION)"
  # Arch versions can't contain hyphens: 2.0.0-beta.1 becomes 2.0.0beta.1.
  printf '%s.r%s.g%s' "${version/-/}" "$(git rev-list --count HEAD)" "$(git rev-parse --short=9 HEAD)"
}

build() {
  arch-meson "$_repo" build --reconfigure \
    -Dtests=disabled \
    -Dpinentry=enabled \
    -Dportal=enabled \
    -Dcalculator=enabled \
    -Dumbriel_harness=disabled \
    -Dgreeter_init=systemd \
    -Dgreeter_dependencies=dbus.service \
    -Dgreeter_user=pollen-greeter \
    -Dgreeter_state_dir=/var/lib/pollen-greeter
  meson compile -C build
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
  install -Dm644 "$_repo/packaging/arch/pollen-login.pam" "$pkgdir/etc/pam.d/pollen-login"
  install -Dm644 "$_repo/packaging/arch/pollen-login-greeter.pam" "$pkgdir/etc/pam.d/pollen-login-greeter"
  install -Dm644 "$_repo/packaging/arch/pollen-greeter.sysusers" "$pkgdir/usr/lib/sysusers.d/pollen-greeter.conf"
  local file
  for file in LICENSE portal/LICENSE umbriel/umbrielfx/LICENSE toolkit/assets/fonts/tabler-icons-license.txt \
    third_party/luau/{LICENSE,lua_LICENSE}.txt third_party/wuffs/LICENSE-MIT; do
    install -Dm644 "$_repo/$file" "$pkgdir/usr/share/licenses/$pkgname/${file//\//-}"
  done
}
