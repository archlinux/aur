# Maintainer: duanluan <duanluan@outlook.com>
pkgname=android-dex-bin
_pkgname=android-dex
pkgver=1.7
pkgrel=1
pkgdesc='Transform Android devices into a desktop experience (prebuilt Linux bundle)'
arch=('x86_64')
url='https://github.com/Shrey113/Android-Dex'
license=('NOASSERTION')
depends=(
  'bash'
  'gtk3'
  'alsa-lib'
  'libglvnd'
  'mesa'
)
optdepends=(
  'android-udev: Android USB device permissions'
  'librsvg: SVG images through the bundled gdk-pixbuf loader'
  'xdg-utils: open links from the app in the default browser'
)
provides=('android-dex')
conflicts=('android-dex')
options=('!strip' '!lto')
source=("${_pkgname}-${pkgver}.zip::https://github.com/Shrey113/Android-Dex/releases/download/Android-Dex-v.1.7/Android_Dex_Linux_x64.zip")
noextract=("${_pkgname}-${pkgver}.zip")
sha256sums=('bb5ca15bf7b85de070270c70181561c94391a089ad4ae4cdd32ad9a68594e083')

package() {
  local install_root="${pkgdir}/opt/${_pkgname}"
  local appimage="Android_Dex_Linux_x64.AppImage"

  # 解开 zip 后运行 AppImage 自带的解包功能（不需要 FUSE），得到 squashfs-root 目录
  cd "${srcdir}"
  bsdtar -xf "${_pkgname}-${pkgver}.zip"
  chmod +x "${srcdir}/${appimage}"
  "${srcdir}/${appimage}" --appimage-extract >/dev/null

  install -dm755 "${install_root}"
  cp -a squashfs-root/. "${install_root}/"

  # AppImage 自带的解包功能会把目录都建成 700、可执行文件给成 777，装到 /opt 下后普通用户进不去。
  # 这里改回 755 / 644；哪些文件可执行以解包结果里有没有执行位为准
  find "${install_root}" -type d -exec chmod 755 {} +
  find "${install_root}" -type f -perm /111 -exec chmod 755 {} +
  find "${install_root}" -type f ! -perm /111 -exec chmod 644 {} +

  install -Dm644 "squashfs-root/usr/share/applications/Android_Dex.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "squashfs-root/usr/share/icons/hicolor/256x256/apps/Android_Dex.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  sed -i \
    -e 's|^Exec=.*|Exec=android-dex|' \
    -e 's|^Icon=.*|Icon=android-dex|' \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # 上游的 run_android_dex.sh 在启动前会关掉 JACK 探测，避免音频初始化卡住几秒；AppRun 里没有这一项
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_pkgname}" <<'SCRIPT'
#!/bin/sh
CPAL_DISABLE_JACK="${CPAL_DISABLE_JACK:-1}"
export CPAL_DISABLE_JACK
exec /opt/android-dex/AppRun "$@"
SCRIPT
}
