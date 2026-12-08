# Maintainer: lumexren <lumexren@gmail.com>

pkgname=helcanium-bin
pkgver=159.0.8154.58
pkgrel=1
pkgdesc="Helium Browser with native Wayland Vulkan rendering and Vulkan Video decoding/encoding (prebuilt)"
arch=('x86_64')
url="https://github.com/lumexren/vulcanium"
license=('BSD-3-Clause')
provides=('helcanium' 'helium-browser')
conflicts=('helium-browser' 'helium-browser-bin' 'helium-browser-beta-bin' 'helcanium')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'brotli'
  'cairo'
  'dav1d'
  'dbus'
  'desktop-file-utils'
  'double-conversion'
  'expat'
  'flac'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'gtk3'
  'harfbuzz'
  'hicolor-icon-theme'
  'highway'
  'libcups'
  'libdrm'
  'libffi'
  'libgcc'
  'libgcrypt'
  'libjpeg-turbo'
  'libpulse'
  'libstdc++'
  'libva'
  'libwebp'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxml2'
  'libxrandr'
  'libxss'
  'mesa'
  'minizip'
  'nspr'
  'nss'
  'openh264'
  'opus'
  'pango'
  'pciutils'
  'simdutf'
  'systemd'
  'systemd-libs'
  'ttf-liberation'
  'vulkan-icd-loader'
  'xdg-utils'
  'zlib'
  'zstd'
)
optdepends=(
  'pipewire: WebRTC desktop sharing under Wayland'
  'kdialog: support for native dialogs in Plasma'
  'gtk4: for --gtk-version=4 (GTK4 IME might work better on Wayland)'
  'qt6-base: Qt support'
  'org.freedesktop.secrets: password storage backend on GNOME, KDE and Xfce'
  'upower: Battery Status API support'
)
backup=('etc/helcanium/default-flags.conf')
options=('!strip')
source=("https://github.com/lumexren/vulcanium/releases/download/v${pkgver}-${pkgrel}/helcanium-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst")
noextract=("helcanium-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst")
sha256sums=('3639015a9b3c60f643a197d84da65c6e9df03e8fe2d6bef9559c278f377a4352')

package() {
  bsdtar -xf "${srcdir}/helcanium-${pkgver}-${pkgrel}-x86_64.pkg.tar.zst" \
    -C "${pkgdir}" \
    --exclude='.BUILDINFO' \
    --exclude='.MTREE' \
    --exclude='.PKGINFO' \
    --exclude='.INSTALL'
}
