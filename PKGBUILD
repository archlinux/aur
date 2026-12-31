# Maintainer: mensylisir <710080675@qq.com>
#
# Repack of the official Linux AppImage (electron-builder; 主进程入口是
# electron/build/main.cjs)。上游只发 x86_64 AppImage，没有 aarch64 产物。
# AppImage 自带 resources/ffmpeg（含 ffmpeg 与 ffprobe，约 51 MB），因此
# 不依赖系统 ffmpeg。AppRun 只是挂载镜像并加 --no-sandbox；这里直接启动
# 二进制并在安装时给 chrome-sandbox 设 setuid 位，不再禁用沙箱。

pkgname=fengmotion-appimage-bin
pkgver=0.2.3
pkgrel=2
pkgdesc='AI video editor built on Remotion with multi-agent orchestration (official Linux AppImage)'
arch=('x86_64')
url='https://github.com/LuFering/FengMotion'
license=('Apache-2.0')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libdrm'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxrender'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=(
  'libappindicator-gtk3: tray icon support'
  'pipewire: WebRTC desktop sharing under Wayland'
)
options=('!strip' '!debug')
source=("LICENSE::https://raw.githubusercontent.com/LuFering/FengMotion/v${pkgver}/LICENSE")
source_x86_64=("FengMotion-${pkgver}-x86_64.AppImage::https://github.com/LuFering/FengMotion/releases/download/v${pkgver}/FengMotion-${pkgver}-x86_64.AppImage")
noextract=("FengMotion-${pkgver}-x86_64.AppImage")
sha256sums=('b2ed840da3a73291a688d54e4209768857bc7a0ee5da4edc8a20c5b38fd14ec3')
sha256sums_x86_64=('4743c77dd06ba2f77dab2410a66bfc450be2892097173933c9663b8e811720d9')

prepare() {
  local _img="${srcdir}/FengMotion-${pkgver}-x86_64.AppImage"
  local _appdir="${srcdir}/squashfs-root"
  local _version

  rm -rf "${_appdir}"
  chmod +x "${_img}"
  if ! ( cd "${srcdir}" && "${_img}" --appimage-extract >/dev/null ); then
    echo 'error: AppImage extraction failed' >&2
    return 1
  fi

  local _f
  for _f in fengmotion-desktop fengmotion-desktop.desktop resources/app.asar; do
    if [[ ! -e "${_appdir}/${_f}" ]]; then
      echo "error: extracted AppImage lacks ${_f}" >&2
      return 1
    fi
  done

  if ! file -b "${_appdir}/fengmotion-desktop" | grep -q 'x86-64'; then
    echo 'error: fengmotion-desktop is not x86-64; the AppImage does not match x86_64' >&2
    return 1
  fi

  _version="$(sed -n 's/^X-AppImage-Version=//p' "${_appdir}/fengmotion-desktop.desktop" | head -n1)"
  if [[ "${_version}" != "${pkgver}" ]]; then
    echo "error: AppImage version ${_version:-<none>} does not match pkgver ${pkgver}" >&2
    return 1
  fi
  # app.asar 未压缩，package.json 可直接 grep，防止版本与载荷错配。
  if ! grep -aq '"version": "0.2.3"' "${_appdir}/resources/app.asar"; then
    echo 'error: app.asar does not report 0.2.3' >&2
    return 1
  fi

  # squashfs 把目录记成 0700（含根目录），普通用户无法进入 /usr/lib，
  # GLib 也就不会加载 desktop 项。
  chmod -R a+rX "${_appdir}"

  sed -i -e 's|^Exec=.*|Exec=/usr/bin/fengmotion-desktop %U|' \
    "${_appdir}/fengmotion-desktop.desktop"
  if ! grep -qx 'Exec=/usr/bin/fengmotion-desktop %U' \
    "${_appdir}/fengmotion-desktop.desktop"; then
    echo 'error: failed to rewrite fengmotion-desktop.desktop Exec' >&2
    return 1
  fi
}

package() {
  local _appdir="${srcdir}/squashfs-root"

  install -dm755 "${pkgdir}/usr/lib/fengmotion-desktop" "${pkgdir}/usr/bin" \
    "${pkgdir}/usr/share/applications"
  cp -a "${_appdir}/." "${pkgdir}/usr/lib/fengmotion-desktop/"
  chmod 755 "${pkgdir}/usr/lib/fengmotion-desktop"
  rm -f "${pkgdir}/usr/lib/fengmotion-desktop/AppRun" \
    "${pkgdir}/usr/lib/fengmotion-desktop/.DirIcon"

  ln -s /usr/lib/fengmotion-desktop/fengmotion-desktop \
    "${pkgdir}/usr/bin/fengmotion-desktop"

  # Chromium 的 setuid 沙箱；文件系统 nosuid 时退化为非特权 user namespace。
  chmod 4755 "${pkgdir}/usr/lib/fengmotion-desktop/chrome-sandbox"

  install -Dm644 "${_appdir}/fengmotion-desktop.desktop" \
    "${pkgdir}/usr/share/applications/fengmotion-desktop.desktop"

  local _icon _size
  for _icon in "${_appdir}"/usr/share/icons/hicolor/*/apps/fengmotion-desktop.png; do
    _size="$(basename "$(dirname "$(dirname "${_icon}")")")"
    install -Dm644 "${_icon}" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}/apps/fengmotion-desktop.png"
  done

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_appdir}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${_appdir}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"

  # 窗口类来自上游 desktopName，GNOME/KDE 靠它把窗口和图标对上。
  if ! grep -qx 'StartupWMClass=FengMotion' \
    "${pkgdir}/usr/share/applications/fengmotion-desktop.desktop"; then
    echo 'error: fengmotion-desktop.desktop lost StartupWMClass=FengMotion' >&2
    return 1
  fi
}
