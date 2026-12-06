# Maintainer: lzsnyy <710080675@qq.com>
#
# Unofficial Linux port of the WorkBuddy international edition (workbuddy.ai),
# which publishes no Linux build.
#
# Layout: the application payload comes from the official Windows archive
# (win32-x64). Its app.asar is platform-neutral JavaScript, and it already
# carries the Linux builds of koffi, @lydell/node-pty and @ban-dal/os-bridge.
# The Electron runtime, the Node/Python session runtimes and the Linux CLI
# helpers (ripgrep, genie-trash) come from the official domestic-edition Linux
# deb. That deb's Electron carries the proprietary "workbuddyStorage" binding
# that sign-in depends on; stock Electron fails with
# CREDENTIAL_BOOTSTRAP_FAILED.
#
# Every artifact is pinned in source=() with a sha256, so makepkg downloads
# exactly what is audited here and the build itself runs fully offline.
#
# See DISCLAIMER and port.sh for the conversion steps.

pkgname=workbuddy-intl-agent
_pkgver=5.12.3.45607466
_build=0c00400a
_hostver=5.11.8.45417984
_hostbuild=2cb2a2cb
_electron=37.10.3
_sandbox=5.13.11
_harness=0.2.0-beta.16
# 载荷声明的 Node 版本；官方 deb 运行时尚未跟上时用它替换运行时 node。
_nodever=22.23.4
pkgver=${_pkgver}_${_build}
pkgrel=3
pkgdesc='AI Agent for everyday office work - WorkBuddy international edition (unofficial Linux port)'
arch=('x86_64' 'aarch64')
url='https://www.workbuddy.ai'
license=('NOASSERTION')
depends=('libsecret' 'libappindicator-gtk3' 'nss' 'alsa-lib' 'gtk3' 'libxss' 'libnotify' 'mesa' 'xdg-utils')
makedepends=('nodejs' 'unzip' 'libarchive' 'file')
optdepends=('gnome-shell-extension-appindicator: tray icon support')
options=('!strip' '!debug')
provides=('workbuddy-international-bin')
conflicts=('workbuddy-international')

_win_archive="WorkBuddy-win32-x64-archive-${_pkgver}-${_build}.zip"
_win_url="https://download.codebuddy.ai/workbuddy/saas/win32-x64-archive/${_win_archive}"

source=(
  'port.sh'
  'asar.cjs'
  'patch.cjs'
  'verify-native.cjs'
  'start.sh'
  'workbuddy-international.desktop'
  'workbuddy-intl-256.png'
  'DISCLAIMER'
)
source_x86_64=(
  "${_win_archive}::${_win_url}"
  "WorkBuddy-linux-x64-deb-${_hostver}-${_hostbuild}.deb::https://download.codebuddy.cn/workbuddy/saas/linux-x64-deb/WorkBuddy-linux-x64-deb-${_hostver}-${_hostbuild}.deb"
  "sandbox-cli-linux-x64-${_sandbox}.tgz::https://registry.npmjs.org/@tencent-ai/sandbox-cli-linux-x64/-/sandbox-cli-linux-x64-${_sandbox}.tgz"
  "agent-harness-linux-x64-${_harness}.tgz::https://registry.npmjs.org/@tencent-ai/agent-harness-linux-x64/-/agent-harness-linux-x64-${_harness}.tgz"
  "node-v${_nodever}-linux-x64.tar.xz::https://nodejs.org/dist/v${_nodever}/node-v${_nodever}-linux-x64.tar.xz"
)
source_aarch64=(
  "${_win_archive}::${_win_url}"
  "WorkBuddy-linux-arm64-deb-${_hostver}-${_hostbuild}.deb::https://download.codebuddy.cn/workbuddy/saas/linux-arm64-deb/WorkBuddy-linux-arm64-deb-${_hostver}-${_hostbuild}.deb"
  "sandbox-cli-linux-arm64-${_sandbox}.tgz::https://registry.npmjs.org/@tencent-ai/sandbox-cli-linux-arm64/-/sandbox-cli-linux-arm64-${_sandbox}.tgz"
  "agent-harness-linux-arm64-${_harness}.tgz::https://registry.npmjs.org/@tencent-ai/agent-harness-linux-arm64/-/agent-harness-linux-arm64-${_harness}.tgz"
  "node-v${_nodever}-linux-arm64.tar.xz::https://nodejs.org/dist/v${_nodever}/node-v${_nodever}-linux-arm64.tar.xz"
)
noextract=(
  "${_win_archive}"
  "WorkBuddy-linux-x64-deb-${_hostver}-${_hostbuild}.deb"
  "WorkBuddy-linux-arm64-deb-${_hostver}-${_hostbuild}.deb"
  "sandbox-cli-linux-x64-${_sandbox}.tgz"
  "sandbox-cli-linux-arm64-${_sandbox}.tgz"
  "agent-harness-linux-x64-${_harness}.tgz"
  "agent-harness-linux-arm64-${_harness}.tgz"
  "node-v${_nodever}-linux-x64.tar.xz"
  "node-v${_nodever}-linux-arm64.tar.xz"
)
sha256sums=(
  '819b2312393fbbe04f3bb696a68613a31952b7007ba13dd091c7f12cb7b04e5f'  # port.sh
  '2948b43b0d7e3a57e848455cd1720b8a2b986c476f7c53c67cd8a969c4b1fd92'  # asar.cjs
  '065911947ca45e73adc1405b14d80c8fe07ae6657b29f0c876c13e89d40d0cb2'  # patch.cjs
  '41c68cc72516123b85d7476c86dbd3ff8d7baecd0c1235be6be06549fa2efbac'  # verify-native.cjs
  '1aa43daf2f30f51bfdc46cc467c8d2145d9a59347b4f9caf4b42957a85c98bdf'  # start.sh
  '502c66ec4df55111144b4efadf34e876d8f040bb35a9b7ce08de6faa97cab507'  # desktop
  '631bd3aadd92f6e94797f299cfc9088149db3950e77fa99d090ccb6eff2253ee'  # icon
  '57d01c547f248e072b3824355de9a1566d0b28b99c47e36d7b467d4e945e3436'  # DISCLAIMER
)
sha256sums_x86_64=(
  '7a997465f14ebb41a39a0e92081043f45d91e193b049fb1c5a31855a51c2226f'
  '916d1a8e08f33b0b6376d6fe99d30fe3e15ba680a03f7ebe50237ee8d7576a22'
  'faec0c15496165d53ddff2e6b25cff4f0475ba8ac1ca8a37c52ebdb17050eacb'
  '834fe6f1a07cecc42ffbd8ef263cc9a1eb08c515457ab1ca0121917cbb88ebe9'
  '1805bcd35e6815559bd2eb97db438d3fdb0eb3a5e6a977b7c1badca76337e9ce'
)
sha256sums_aarch64=(
  '7a997465f14ebb41a39a0e92081043f45d91e193b049fb1c5a31855a51c2226f'
  '1981b6665fcc1d1a356c438c54236c1d0e4559b40f5430da48da166e74113e3a'
  '2393f87f0b7aa4f5bfeaab6e48f36898b41f0029b8aba97b43df94267c3f4995'
  '6651fa80faac30d822a9ee3e44f342db26f381110c5da5ef3b931eb8c7d4e704'
  '6287aa46b6c375d816e63ae66d024fbbfd70404825aabdfdf898a970871d2f4b'
)

build() {
  local machine
  case "${CARCH}" in
    x86_64)
      machine=x64
      export HOST_DEB="${srcdir}/WorkBuddy-linux-x64-deb-${_hostver}-${_hostbuild}.deb"
      export SANDBOX_TGZ="${srcdir}/sandbox-cli-linux-x64-${_sandbox}.tgz"
      export HARNESS_TGZ="${srcdir}/agent-harness-linux-x64-${_harness}.tgz"
      ;;
    aarch64)
      machine=arm64
      export HOST_DEB="${srcdir}/WorkBuddy-linux-arm64-deb-${_hostver}-${_hostbuild}.deb"
      export SANDBOX_TGZ="${srcdir}/sandbox-cli-linux-arm64-${_sandbox}.tgz"
      export HARNESS_TGZ="${srcdir}/agent-harness-linux-arm64-${_harness}.tgz"
      ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  export WIN_ZIP="${srcdir}/${_win_archive}"
  export NODE_TARBALL="${srcdir}/node-v${_nodever}-linux-${machine}.tar.xz"
  export MACHINE="${machine}"
  export EXPECTED_ELECTRON="${_electron}"
  export EXPECTED_SANDBOX="${_sandbox}"
  export EXPECTED_HARNESS="${_harness}"
  export WORK_DIR="${srcdir}/build-work"
  export OUT_DIR="${srcdir}/app-out"
  export SCRIPT_DIR="${srcdir}"

  bash "${srcdir}/port.sh"

  # Smoke-test every native component against the runtimes we ship.
  ELECTRON_RUN_AS_NODE=1 "${srcdir}/app-out/workbuddy" \
    "${srcdir}/verify-native.cjs" "${srcdir}/app-out"
  "${srcdir}/app-out/resources/runtime/node/bin/node" \
    "${srcdir}/verify-native.cjs" "${srcdir}/app-out" --cli
}

package() {
  install -dm755 "${pkgdir}/opt/workbuddy-international"
  cp -a "${srcdir}/app-out/." "${pkgdir}/opt/workbuddy-international/"
  install -Dm755 "${srcdir}/start.sh" \
    "${pkgdir}/opt/workbuddy-international/start.sh"

  # Named after the window class pinned in start.sh so the task manager
  # associates windows with this entry and its icon.
  install -Dm644 "${srcdir}/workbuddy-international.desktop" \
    "${pkgdir}/usr/share/applications/workbuddy-international.desktop"

  install -Dm644 "${srcdir}/workbuddy-intl-256.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/workbuddy-international.png"
  install -Dm644 "${srcdir}/workbuddy-intl-256.png" \
    "${pkgdir}/usr/share/pixmaps/workbuddy-international.png"

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/workbuddy-international" <<'LAUNCHER'
#!/bin/sh
# Wayland 下 Electron 注册全局快捷键会走 XDG GlobalShortcuts portal，GNOME 会弹
# "Add Keyboard Shortcuts" 授权窗；app 启动时无条件注册默认的 Shift+Alt+W。
# 这里导出环境变量，由 patch.cjs 在 register() 里跳过「仍为默认值」的注册，
# 用户自定义过的快捷键仍照常注册；X11 不设置，行为不变。
if [ "${XDG_SESSION_TYPE:-}" = wayland ] || [ -n "${WAYLAND_DISPLAY:-}" ]; then
  export WORKBUDDY_WAYLAND_NO_DEFAULT_SHORTCUT=1
fi
exec /opt/workbuddy-international/start.sh "$@"
LAUNCHER

  install -Dm644 "${srcdir}/DISCLAIMER" \
    "${pkgdir}/usr/share/licenses/${pkgname}/DISCLAIMER"
}
