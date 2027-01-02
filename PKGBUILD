# Maintainer: illusory <becomeillusory@gmail.com>
# 自用维护：重打包 pollen（Noctalia 团队的整套 Wayland 桌面：Umbriel 合成器 + Pollen Desktop
#   + Greeter + Luciole + portal 等）。
#   源码由 aur-auto-update CI 用 cachyos-v3 容器编译出 .pkg.tar.zst 发到本仓库
#   GitHub Release（tag: pollen-latest），这里只做解包重装。版本随上游 monorepo git
#   rev-count 单调递增（1.3.1.r<N>.g<sha>），含字母段不能走字典序比较，包脚本
#   用字符串相等判更新。sha256 锁构建时产物，source 直连 GitHub。
pkgname=pollen-git-v3-bin
pkgver=1.3.1.r1143.ge72f03b
pkgrel=1
pkgdesc="A Linux desktop that's easy to learn and yours to shape（自用维护，CI 自编译 x86-64-v3 重打包版）"
arch=('x86_64')
url='https://github.com/noctalia-dev/pollen'
license=('MIT')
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
optdepends=(
  'kitty: terminal opened by the default shortcut'
  'accountsservice: manage user accounts in Settings'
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
provides=('pollen' 'umbriel' 'luciole' 'pinentry-pollen' 'pollen-calc' 'xdg-desktop-portal-umbriel' 'xdg-desktop-portal-impl')
conflicts=('pollen' 'pollen-git' 'umbriel' 'umbriel-git' 'luciole' 'pinentry-pollen' 'pollen-calc' 'xdg-desktop-portal-umbriel')
backup=('etc/pam.d/pollen-login' 'etc/pam.d/pollen-login-greeter')
source=("${pkgname}-${pkgver}.pkg.tar.zst::https://github.com/Become-ILLUSORY/aur-auto-update/releases/download/pollen-latest/pollen-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=('b018676b73edcc7f88e7c0b563a5c9ad7c67f86e8f18da081e052d2da1772888')

package() {
  bsdtar -xf "$srcdir/${pkgname}-${pkgver}.pkg.tar.zst" \
    -C "$pkgdir" --exclude '.PKGINFO' --exclude '.MTREE' --exclude '.BUILDINFO'
}
