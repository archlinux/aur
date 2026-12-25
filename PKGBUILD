# Maintainer: MiaoZeKai <a123456qwe1911@outlook.com>
# Upstream publishes only a Debian package for Linux; this repacks it.

pkgname=openremote-bin
pkgver=0.4.1
pkgrel=2
pkgdesc='Open-source cross-platform remote desktop with LAN pairing and self-hosting'
arch=('x86_64')
url='https://github.com/pepedd864/open-remote'
license=('GPL-3.0-only')
depends=(
  'at-spi2-core'
  'cairo'
  'fontconfig'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'harfbuzz'
  'libdrm'
  'libepoxy'
  'libpulse'
  'libva'
  'libx11'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxrandr'
  'libxtst'
  'opus'
  'pango'
  # pw-cat, used for microphone capture, is shipped by pipewire-audio.
  'pipewire-audio'
  'wayland'
  'zlib'
)
makedepends=('patchelf' 'zstd')
optdepends=('noto-fonts-cjk: Chinese, Japanese and Korean font rendering')
provides=('openremote')
conflicts=('openremote')
options=('!strip' '!debug')

# Build commit for this release asset, as listed in SOURCE_COMMIT.txt.
_commit=85c3408d6f169619c3820b6d30633305767b6acd
_deb="open-remote-linux-x64-${pkgver}.deb"
source=(
  # CNB is the official mirror; same file/hash as GitHub, much faster in China.
  # GitHub fallback (if CNB is unavailable):
  #   https://github.com/pepedd864/open-remote-releases/releases/download/v${pkgver}/open-remote-linux-x64.deb
  "${_deb}::https://cnb.cool/openremote-app/open-remote-release/-/releases/download/v${pkgver}/open-remote-linux-x64.deb"
  "LICENSE::https://raw.githubusercontent.com/pepedd864/open-remote/${_commit}/LICENSE"
  "NOTICE::https://raw.githubusercontent.com/pepedd864/open-remote/${_commit}/NOTICE"
)
sha256sums=('a39957a72ae62a7b289e1183a9eb01bcf8d8aaf42ffe097565376df8729b4cae'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
            '3495c97febfd2dadcf5a5365836e75feeb42d692c599d60a89540800aa937665')
noextract=("${_deb}")

# Upstream's desktop file, systemd unit and updater all expect /opt/openremote.
package() {
  # The .deb is an ar archive containing data.tar.zst; no dpkg needed.
  ar p "${srcdir}/${_deb}" data.tar.zst |
    tar -x --zstd --no-same-owner --no-same-permissions -C "${pkgdir}"

  # Replace build-machine RUNPATHs with the package's own library directory.
  for _lib in liburl_launcher_linux_plugin.so libdesktop_multi_window_plugin.so libdartjni.so; do
    patchelf --set-rpath '$ORIGIN' "${pkgdir}/opt/openremote/lib/${_lib}"
  done

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/openremote/OpenRemote "${pkgdir}/usr/bin/openremote"
  ln -s /opt/openremote/open-remote "${pkgdir}/usr/bin/open-remote"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
