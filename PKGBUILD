# Maintainer: mensylisir <710080675@qq.com>

# Kimi Work 官方 Windows 客户端的 Linux 重打包，国内版：区域判定被固定为
# china，不随登录账号或区域标记切换；同时默认关闭 launcher 全局快捷键，
# 避免 Wayland 下触发 GNOME 的快捷键授权弹窗。应用资源放在独立 /opt 前缀，
# 通过系统 electron43 运行，与国际版、kimi-work-bin 可并存。

pkgname=kimi-work-cn-bin
pkgver=3.2.33
pkgrel=1
_prefix='/opt/kimi-work-cn'
pkgdesc='Kimi Work desktop client, mainland China build pinned to the China region'
arch=('x86_64')
url='https://www.kimi.com/products/kimi-work'
license=('LicenseRef-proprietary')
depends=(
  'electron43'
  'git'
  'python'
  'uv'
)
makedepends=('7zip' 'asar' 'nodejs')
options=('!strip')

source=(
  'daimon.sh'
  'node.sh'
  'patch-region.js'
  'kimi-work-cn.sh'
  'kimi-work-cn.desktop'
  'LICENSE'
  'kimi-work-cn-16.png'
  'kimi-work-cn-22.png'
  'kimi-work-cn-24.png'
  'kimi-work-cn-32.png'
  'kimi-work-cn-48.png'
  'kimi-work-cn-64.png'
  'kimi-work-cn-128.png'
  'kimi-work-cn-256.png'
  'kimi-work-cn-512.png'
)
source_x86_64=("kimi_${pkgver}.exe::https://kimi-img.moonshot.cn/app/download/windows/kimi_${pkgver}.exe")
noextract=("kimi_${pkgver}.exe")
sha256sums=(
  '85e9c4268a8ee267755f0f3faa4b7cd957db27d57d0c22d53cb2c691d34f0ec2'
  '817e0d47bca30dfb87aa2e9df40fb94ba1d3704305d2b6b0f2b4359e4ab7e304'
  'dffdf0621e4a4fa18eeacc20cb7465b0cd90da83f1b703fd900e1616db5730b9'
  '51c1c2a95bc83082315531565fdb240af49967614c6eb098e339ae8594782e6f'
  '45c7624addd5a291ee020b20f7f890608c9291306a9d65905371583636648e41'
  'ab973d8d007cfed09bf051378baf4fd220f545a5533ab5e9269aad8674e7f468'
  '8bfaa226debe5d2c93c37255c053eebe82f4b1164a71f76662dffdac89386abb'
  '0cc4736687d61921ad238ce0336f3172a8017e7c19a8de3067e753b01480de43'
  '4f5453fe90bf6ba870b39bb4049e457e765c9f65ea311dc22b7028cfe85e7d7e'
  '52e32d5bbdc69204488389e8e765a4278fc5890c3cd609c62951d0aa27db8e32'
  '34ab529bf563ac54ee50d15faf738cbe7599651ad5efdf25f7f53676fee41cc7'
  'b088782554b29c477040efc9cc89a140e33efa37783163e7cc91e26818528234'
  '94432694fb4caf64a8452310088d5b246e2962a7a103ecadadd76d968881ac05'
  '16f116e8e339461c564e6fcc97b7521995cb07a044504f4cd65442e37cc7eb60'
  '7d0518c3ae35ebfbd84e59adadb70a4c282a0111ada91a772dd2a125a0d6696b'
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

  node "${srcdir}/patch-region.js" "${srcdir}/app" china kimi-desktop-cn
  grep -qF 'return "china";' "${srcdir}/app/out/main/index.js"
  # 3.2.30 起上游只剩区域判定与设备区域两个 getter（无自带 china 字面量），
  # 补丁后应恰好出现 2 处。
  [ "$(grep -cF 'return "china";' "${srcdir}/app/out/main/index.js")" -ge 2 ]
  grep -qE '_0x[0-9a-f]+ = null, _0x[0-9a-f]+ = "china";' \
    "${srcdir}/app/out/main/index.js"
  grep -qF '(process.env["KIMI_WORK_RESOURCES"] || process[' \
    "${srcdir}/app/out/main/index.js"
  grep -qF '"launcherEnabled": ![], "launcherShortcut": ' \
    "${srcdir}/app/out/main/index.js"
  grep -qE '"launcherEnabled": _0x[0-9a-f]+\[("launcherEnabled"|_0x[0-9a-f]+\([0-9]+\))\] === !!\[\],' \
    "${srcdir}/app/out/main/index.js"
  # 3.2.33 删掉了运行时 app.setDesktopName 覆盖，窗口类名只来自 package.json。
  grep -qF '"desktopName": "kimi-work-cn.desktop"' "${srcdir}/app/package.json"

  asar pack "${srcdir}/app" "${srcdir}/app.asar"
}

package() {
  install -Dm644 "${srcdir}/app.asar" "${pkgdir}${_prefix}/app.asar"

  install -dm755 "${pkgdir}${_prefix}/resources"
  cp -a "${srcdir}/payload/resources/resources/." \
    "${pkgdir}${_prefix}/resources/"
  find "${pkgdir}${_prefix}/resources" -type d -exec chmod 755 '{}' +

  install -Dm755 "${srcdir}/kimi-work-cn.sh" "${pkgdir}/usr/bin/kimi-work-cn"
  install -Dm644 "${srcdir}/kimi-work-cn.desktop" \
    "${pkgdir}/usr/share/applications/kimi-work-cn.desktop"
  local _size
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/kimi-work-cn-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/kimi-work-cn.png"
  done
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
