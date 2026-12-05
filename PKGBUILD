# Maintainer: duanluan <duanluan@outlook.com>
#
# OpenKodo Code 是 MIT 开源项目（Orca 的 fork），官方 Linux 产物只有预编译的
# tar.gz（源码要走完整的 pnpm + electron-builder 构建链），按
# docs/aur-packaging-rules.md 第 1 节，预编译产物加 -bin 后缀。
#
# 官方 deb/rpm 装到 /opt/OpenKodo：GUI 主程序在应用根目录，CLI 入口是
# resources/bin/openkodo（app 内的 CLI 安装器往用户 PATH 装的也是这个名字）。
# 本包跟随官方布局：/usr/bin/openkodo 打开 IDE，CLI shim 挂在
# /usr/bin/openkodo-ide（官方 deb 的 after-install 对系统级 CLI 用的名字）。
#
# 官方目前只有 x64 的 Linux 构建，暂无 aarch64（electron-builder 配置里已预留
# arm64 产物名，等上游发布后可加）。

pkgname=openkodo-bin
_pkgname=openkodo
pkgver=0.1.3
pkgrel=1
pkgdesc='Agent IDE for the OpenKodo subscription (official prebuilt build)'
arch=('x86_64')
url='https://openkodo.dev/'
license=('MIT')
# 打包的 Electron 运行时自带全套依赖库，这里列的是主程序实际加载的系统库
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcloudproviders'
  'libcups'
  'libdrm'
  'libepoxy'
  'libnotify'
  'libsecret'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'util-linux-libs'
  'wayland'
  'xdg-utils'
)
# 官方 deb 声明的可选运行组件：computer-use 智能体和无头 serve 模式
optdepends=(
  'libappindicator-gtk3: system tray icon support'
  'python: agent computer-use runtime'
  'python-gobject: agent computer-use desktop automation'
  'xdotool: agent computer-use input automation'
  'xclip: agent computer-use clipboard access'
  'xorg-server-xvfb: headless openkodo serve mode'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_base_url="https://github.com/OpenKodo/openkodo/releases/download/v${pkgver}-openkodo"
source=(
  "openkodo-linux-${pkgver}.tar.gz::${_base_url}/openkodo-linux.tar.gz"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/OpenKodo/openkodo/v${pkgver}-openkodo/LICENSE"
  'openkodo.desktop'
  'openkodo.png'
)
noextract=("openkodo-linux-${pkgver}.tar.gz")
sha256sums=('5cad52cb82561979e13f4ee394b0abf615712c41ef6935ee64ded8a819ee5c1e'
            'ff1b611f80580d49f4b97e93a97b24eb050b0671b26b8afe16341fab699112f3'
            '2703c45d5db6ce7e265d11a4ca719b5ad298b597a1c76400823ea195ceba1c38'
            '3194be656c8d9ae2f17bcfc48fa724520a81dba9e1e65ed06169dac31b858bd1')

package() {
  local upstream_root="${pkgdir}/opt/OpenKodo"

  # 官方发布的关键文件齐了才继续，防止上游改布局后打出空包
  for required_path in \
    "${srcdir}/openkodo-linux-${pkgver}.tar.gz"; do
    [[ -s "${required_path}" ]] || {
      printf 'missing required upstream path: %s\n' "${required_path}" >&2
      return 1
    }
  done

  # 官方 deb 的安装目录就是 /opt/OpenKodo（after-install.sh 的第一个探测路径）
  install -dm755 "${upstream_root}"
  bsdtar -C "${upstream_root}" --strip-components=1 -xf \
    "${srcdir}/openkodo-linux-${pkgver}.tar.gz"

  for required_path in \
    "${upstream_root}/openkodo" \
    "${upstream_root}/chrome-sandbox" \
    "${upstream_root}/resources/app.asar" \
    "${upstream_root}/resources/bin/openkodo" \
    "${upstream_root}/LICENSE.electron.txt" \
    "${upstream_root}/LICENSES.chromium.html"; do
    [[ -e "${required_path}" ]] || {
      printf 'missing required upstream path: %s\n' "${required_path}" >&2
      return 1
    }
  done

  # Electron 沙箱助手保持 setuid：无特权 user namespaces 的主机上也要能跑
  chmod 4755 "${upstream_root}/chrome-sandbox"

  # GUI 主程序；CLI shim 用官方 deb 的系统级命令名 openkodo-ide
  install -dm755 "${pkgdir}/usr/bin"
  ln -s '/opt/OpenKodo/openkodo' "${pkgdir}/usr/bin/${_pkgname}"
  ln -s '/opt/OpenKodo/resources/bin/openkodo' "${pkgdir}/usr/bin/openkodo-ide"

  # 图标 512x512：hicolor 的 index.theme 没有 1024x1024 目录，放那里找不到
  install -Dm644 "${srcdir}/openkodo.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"

  # desktop 入口：StartupWMClass/Categories/MimeType 都取自官方
  # electron-builder.config.cjs 的 linux 段
  install -Dm644 "${srcdir}/openkodo.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

  # 许可证：上游 MIT 文本 + 包内自带的 Electron/Chromium 声明
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${upstream_root}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  install -Dm644 "${upstream_root}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
