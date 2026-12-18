# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=lvgl-editor-bin
pkgver=2.2.0
pkgrel=1
pkgdesc='LVGL editor (AppImage)'
url='https://lvgl.io/editor'
# The license is not completely clear. It is free (as in beer) for hobby projects
license=('LicenseRef-LVGL-Pro-Editor')
arch=('x86_64')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2' 'glibc' 'gtk3'
         'libcups' 'libgcc' 'libsecret' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage'
         'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango'
         'systemd-libs')
optdepends=('python: debugging with the bundled LLDB extension')
makedepends=()
options=('!strip')

source=(
  "https://github.com/lvgl/lvgl_editor/releases/download/v${pkgver}/LVGL_Pro_Editor-${pkgver}-linux.AppImage"
  'lvgl-editor'
  'LICENSE'
)

sha256sums=(
  '0b5affaa9641dd8a3a4578e36149fa19fabd4bf7aa544b9ef8cd046207646539'
  'e6f3d47b68410a1cd27ac3d5bd10dd660ff0659dab7a48d94c06c8380fcadcff'
  '287824f938997bd4204326c9d9f435698b227e458a9fb296b685747c7420f8a7'
)

prepare() {
  [[ -d squashfs-root ]] && rm -rf squashfs-root
  appimg="LVGL_Pro_Editor-${pkgver}-linux.AppImage"
  chmod 755 "${appimg}"
  "./${appimg}" --appimage-extract
  hardlink --content --maximize squashfs-root
  find squashfs-root -type d -exec chmod go+rx '{}' '+'
  cd squashfs-root
  sed -i 's#Exec=AppRun %U#Exec=/opt/lvgl-editor/AppRun --no-sandbox %U#' io.lvgl.pro-editor.desktop
}

package() {
  install -Dm755 lvgl-editor "${pkgdir}/usr/bin/lvgl-editor"
  install -Dm644 squashfs-root/io.lvgl.pro-editor.desktop "${pkgdir}/usr/share/applications/lvgl-editor.desktop"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  # TODO: icons
  install -dm755 "${pkgdir}/opt"
  mv squashfs-root "${pkgdir}/opt/lvgl-editor"
}
