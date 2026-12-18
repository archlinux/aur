# Maintainer: mensylisir <710080675@qq.com>

# Kimi Work 官方 Windows 客户端的 Linux 重打包，国际版：区域判定被固定为
# overseas，不随登录账号或区域标记切换；同时默认关闭 launcher 全局快捷键，
# 避免 Wayland 下触发 GNOME 的快捷键授权弹窗。应用资源放在独立 /opt 前缀，
# 通过系统 electron43 运行，与国内版、kimi-work-bin 可并存。

pkgname=kimi-work-intl-bin
pkgver=3.2.33
pkgrel=1
_prefix='/opt/kimi-work-intl'
pkgdesc='Kimi Work desktop client, international build pinned to the overseas region'
arch=('x86_64')
url='https://www.kimi.ai/products/kimi-work'
license=('LicenseRef-proprietary')
depends=(
  'electron43'
  'git'
  'python'
  'uv'
)
makedepends=('7zip' 'asar' 'nodejs')
conflicts=('kimi-work-bin' 'kimi-bin')
options=('!strip')

source=(
  'daimon.sh'
  'node.sh'
  'patch-region.js'
  'kimi-work-intl.sh'
  'kimi-work-intl.desktop'
  'LICENSE'
  'kimi-work-intl-16.png'
  'kimi-work-intl-22.png'
  'kimi-work-intl-24.png'
  'kimi-work-intl-32.png'
  'kimi-work-intl-48.png'
  'kimi-work-intl-64.png'
  'kimi-work-intl-128.png'
  'kimi-work-intl-256.png'
  'kimi-work-intl-512.png'
)
source_x86_64=("kimi_${pkgver}.exe::https://kimi-img.moonshot.cn/app/download/windows/kimi_${pkgver}.exe")
noextract=("kimi_${pkgver}.exe")
sha256sums=(
  '85e9c4268a8ee267755f0f3faa4b7cd957db27d57d0c22d53cb2c691d34f0ec2'
  '817e0d47bca30dfb87aa2e9df40fb94ba1d3704305d2b6b0f2b4359e4ab7e304'
  'dffdf0621e4a4fa18eeacc20cb7465b0cd90da83f1b703fd900e1616db5730b9'
  'dc2c12c5fff0b616dd983b6fb07f426dcefa1167e0d05bbc807fc7346da0ef9b'
  '3f7d7bbc4b0f443344755ac0dee7d5752e3c51018134467f8748b0862b86f41a'
  'ab973d8d007cfed09bf051378baf4fd220f545a5533ab5e9269aad8674e7f468'
  'ec2fdd965bb39409c760be81f1fc2bd5b6b4dc4fd92ee03154d294628aa7c22e'
  '6de885632091f0bc686f776fcd56f535ec0ac2076a3bed4f764dda0c3dbbf623'
  'fdb067eb643c2cd74a1200a63a6aedfe6666a26e918da64c0401071980ad57d7'
  '11f641d8c8d9ad76c993c9ede4783821543091e787ffcb67c46f27e702cae4a4'
  'c0e0e5dea6d5190a968e7e929dd55e4447675c160b34c60b4ab7d4e5ab09d381'
  '2635e419b2e1e2cade3bfa77cce867f3fd003b73e6b1c9d992c58d3eca388534'
  '2764a2d61ba3f6cdfc9f24af640231bfbd4e2d3448ed275880a7e21fca9b84bd'
  '758ec7d735b8c0d1f60c7b90b973d9e8eb35b28cb2d03f54c1c90f59e93f8211'
  'd9f243a8c065835ff02c2fd812266589a164a9695357ab694b28824f83a1b7e8'
)
sha256sums_x86_64=('070190f6f56500153f622f033f52b217248db4fab84d37aa6077749d41ec481f')

prepare() {
  local _res="${srcdir}/payload/resources/resources"
  local _daimon="${_res}/daimon-bundle"

  rm -rf "${srcdir}/nsis" "${srcdir}/payload" "${srcdir}/app" \
    "${srcdir}/app.asar"
  mkdir -p "${srcdir}/nsis" "${srcdir}/payload"

  7z x -y "${srcdir}/kimi_${pkgver}.exe" -o"${srcdir}/nsis"
  7z x -y "${srcdir}/nsis/\$PLUGINSDIR/app-64.7z" -o"${srcdir}/payload"
  asar extract "${srcdir}/payload/resources/app.asar" "${srcdir}/app"
  install -dm755 "${_daimon}"
  local _archive
  for _archive in core git python uv; do
    tar -xzf "${_res}/daimon-${_archive}.tar.gz" -C "${_daimon}"
  done

  # Windows 可执行文件和 win32 工具链无法在 Linux 运行；依赖系统 git/python/uv。
  find "${srcdir}/app" "${_daimon}" -type f -iname '*.exe' -delete
  find "${_res}" -maxdepth 1 -type f -iname '*.exe' -delete
  # 解压后的 bundle 直接使用；组件归档只在 win32 下参考，Linux 包里是死重量。
  rm -f "${_res}"/daimon-*.tar.gz
  find "${_res}/runtime" -maxdepth 1 -type f -iname '*.cmd' -delete
  find "${_daimon}/runtime" -type f \( \
    -iname '*.dll' -o \
    -iname '*.cmd' -o \
    -iname '*.ps1' -o \
    -iname '*.bat' \
  \) -delete
  find "${_daimon}/runtime" -type d -empty -delete

  # TypeScript 源码不是运行时资源。
  find "${srcdir}/app" "${_daimon}" -type f \( \
    -iname '*.ts' -o \
    -iname '*.mts' -o \
    -iname '*.cts' -o \
    -iname '*.tsx' \
  \) -delete

  # daimon 的 package.json 列出了构建期 devDependencies；删除后必须确认已移除，
  # 上游改格式时让构建失败而不是静默打包进无用依赖。
  sed -i \
    '/^  "devDependencies": {$/,/^  },$/d' \
    "${_daimon}/app/daimon/package.json"
  if grep -q '"devDependencies"' "${_daimon}/app/daimon/package.json"; then
    echo "error: devDependencies still present in daimon package.json" >&2
    return 1
  fi

  # 上游 kimi-daimon 会在运行时下载 Node v24.15.0，且 payload 里没有 Linux 版
  # bin/daimon；这里换成离线包装脚本。
  install -Dm755 "${srcdir}/daimon.sh" "${_daimon}/bin/daimon"
  install -Dm755 "${srcdir}/node.sh" "${_daimon}/runtime/node"

  node "${srcdir}/patch-region.js" "${srcdir}/app" overseas kimi-desktop-intl
  grep -qF 'return "overseas";' "${srcdir}/app/out/main/index.js"
  # 3.2.33 上游不再自带 "overseas" 字面量，只剩区域判定与设备区域两个 getter。
  [ "$(grep -cF 'return "overseas";' "${srcdir}/app/out/main/index.js")" -ge 2 ]
  grep -qE '_0x[0-9a-f]+ = null, _0x[0-9a-f]+ = "overseas";' \
    "${srcdir}/app/out/main/index.js"
  grep -qF '(process.env["KIMI_WORK_RESOURCES"] || process[' \
    "${srcdir}/app/out/main/index.js"
  grep -qF '"launcherEnabled": ![], "launcherShortcut": ' \
    "${srcdir}/app/out/main/index.js"
  grep -qE '"launcherEnabled": _0x[0-9a-f]+\[("launcherEnabled"|_0x[0-9a-f]+\([0-9]+\))\] === !!\[\],' \
    "${srcdir}/app/out/main/index.js"
  # 3.2.33 删掉了运行时 app.setDesktopName 覆盖，窗口类名只来自 package.json。
  grep -qF '"desktopName": "kimi-work-intl.desktop"' "${srcdir}/app/package.json"

  asar pack "${srcdir}/app" "${srcdir}/app.asar"
}

package() {
  install -Dm644 "${srcdir}/app.asar" "${pkgdir}${_prefix}/app.asar"

  install -dm755 "${pkgdir}${_prefix}/resources"
  cp -a "${srcdir}/payload/resources/resources/." \
    "${pkgdir}${_prefix}/resources/"
  find "${pkgdir}${_prefix}/resources" -type d -exec chmod 755 '{}' +

  install -Dm755 "${srcdir}/kimi-work-intl.sh" "${pkgdir}/usr/bin/kimi-work"
  install -Dm644 "${srcdir}/kimi-work-intl.desktop" \
    "${pkgdir}/usr/share/applications/kimi-work-intl.desktop"
  local _size
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/kimi-work-intl-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/kimi-work-intl.png"
  done
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
