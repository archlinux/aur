# Maintainer: lzsnyy <710080675@qq.com>
#
# Binary repack of the official Antumi Linux deb.
#
# Antumi is an Electron application installed under /opt/Antumi together with
# its Node backend (resources/backend) and prebuilt Linux backend archives.
# The deb is used verbatim and only the desktop Exec is routed through
# /usr/bin/antumi so the package can set the Wayland flags and app id.
#
# Upstream publishes a single 1024x1024 icon; this package generates the
# standard hicolor sizes from it.

pkgname=antumi-bin
pkgver=2026.12.2
pkgrel=1
pkgdesc='Antumi — multi-agent workbench for Claude Code, Codex, Cursor and more (official Linux build)'
arch=('x86_64')
url='https://github.com/flyhero/antumi'
license=('Apache-2.0')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'dbus'
  'gcc-libs'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libappindicator-gtk3: tray icon support')
makedepends=('imagemagick' 'libarchive')
provides=('antumi')
conflicts=('antumi')
options=('!strip' '!debug')

source=(
  'antumi.sh'
  'antumi.desktop'
  "LICENSE::https://raw.githubusercontent.com/flyhero/antumi/v${pkgver}/LICENSE"
)
source_x86_64=("Antumi-${pkgver}-linux-amd64.deb::https://github.com/flyhero/antumi/releases/download/v${pkgver}/Antumi-${pkgver}-linux-amd64.deb")
noextract=("Antumi-${pkgver}-linux-amd64.deb")
sha256sums=(
  6fcf0fabfcb5afb11fabf605941b8bbf89e4a677e3585599b2ae87bb49a4d64c
  a0a9a440476c58c9a249321a7c956ec2c639fd413dbea963ec7b9cf4301cfff8
  '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
)
sha256sums_x86_64=('8f9ef3da0cce1a175157b16360b6774949796d8c5d88315c9b1bcfb1e73756a4')

build() {
  rm -rf "${srcdir}/extract"
  install -dm755 "${srcdir}/extract"
  bsdtar -xf "${srcdir}/Antumi-${pkgver}-linux-amd64.deb" -C "${srcdir}/extract"
  bsdtar -xf "${srcdir}/extract/data.tar.xz" -C "${srcdir}/extract"
}

package() {
  install -dm755 "${pkgdir}/opt"
  cp -a "${srcdir}/extract/opt/Antumi" "${pkgdir}/opt/Antumi"

  local size icon
  icon="${srcdir}/extract/usr/share/icons/hicolor/1024x1024/apps/antumi.png"
  for size in 16 24 32 48 64 96 128 256 512 1024; do
    install -Dm644 "${icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/antumi.png"
    if [ "${size}" != 1024 ]; then
      magick "${icon}" -resize "${size}x${size}" -strip \
        "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/antumi.png"
    fi
  done

  install -Dm644 "${srcdir}/antumi.desktop" \
    "${pkgdir}/usr/share/applications/antumi.desktop"
  install -Dm755 "${srcdir}/antumi.sh" "${pkgdir}/usr/bin/antumi"
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
