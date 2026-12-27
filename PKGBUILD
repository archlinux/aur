# Maintainer: minpeter <minpeter@users.noreply.github.com>
# Contributor: minpeter <kali2005611@gmail.com>
# Repository: https://github.com/minpeter/aur-zuse-bin

pkgname=zuse-bin
pkgver=0.30.1
pkgrel=1
pkgdesc='Desktop and browser control plane for coding agents'
arch=('x86_64' 'aarch64')
url='https://github.com/opcodehq/zuse'
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'json-glib'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'openssl'
  'vulkan-icd-loader'
  'wayland'
  'webkit2gtk-4.1'
  'zlib'
)
optdepends=(
  'xdg-utils: open external links in the default browser'
)
# The upstream binary is called zuse. AUR's zuse-git is an unrelated IRC
# client that installs the same /usr/bin/zuse, so both cannot coexist.
provides=('zuse')
conflicts=('zuse' 'zuse-git')
options=('!debug' '!strip')
makedepends=('libarchive')

source_x86_64=("https://github.com/opcodehq/zuse/releases/download/v${pkgver}/zuse-${pkgver}-linux-x86_64.deb")
source_aarch64=("https://github.com/opcodehq/zuse/releases/download/v${pkgver}/zuse-${pkgver}-linux-aarch64.deb")
sha256sums_x86_64=('92a54dd705ab359ff20a7cff28637bef16722b39eeebd0c0bd7cf4a27a1859f8')
sha256sums_aarch64=('a90217cb00b366e50d4aa68c4051e84624809328a42c7f8b416199f6bc9f72eb')
noextract=(
  "zuse-${pkgver}-linux-x86_64.deb"
  "zuse-${pkgver}-linux-aarch64.deb"
)

prepare() {
  rm -rf "${srcdir}/deb"
  mkdir -p "${srcdir}/deb/data"
  bsdtar -xf "${srcdir}/zuse-${pkgver}-linux-${CARCH}.deb" -C "${srcdir}/deb"
  bsdtar -xf "${srcdir}"/deb/data.tar.* -C "${srcdir}/deb/data"
}

package() {
  cd "${srcdir}/deb/data"

  install -dm755 "${pkgdir}/usr/lib"
  cp -a opt/zuse "${pkgdir}/usr/lib/"
  # The user-level installer is not used by a system package.
  rm -f "${pkgdir}/usr/lib/zuse/install.py"

  install -Dm644 usr/share/applications/sh.zuse.app.desktop \
    "${pkgdir}/usr/share/applications/sh.zuse.app.desktop"
  sed -i 's|^Exec=.*|Exec=zuse %u|' \
    "${pkgdir}/usr/share/applications/sh.zuse.app.desktop"

  install -Dm644 usr/share/icons/hicolor/1024x1024/apps/sh.zuse.app.png \
    "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/sh.zuse.app.png"

  # Keep the package manager in charge: the built-in updater stays
  # report-only unless the user explicitly opts back in.
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/zuse" <<'EOF'
#!/bin/sh
export ZUSE_AUTO_UPDATE="${ZUSE_AUTO_UPDATE:-0}"
exec /usr/lib/zuse/bin/zuse "$@"
EOF
  ln -s /usr/lib/zuse/bin/zuse-server "${pkgdir}/usr/bin/zuse-server"
  ln -s /usr/lib/zuse/bin/zuse-relay "${pkgdir}/usr/bin/zuse-relay"
}
