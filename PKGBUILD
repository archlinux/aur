# Maintainer: mensylisir <710080675@qq.com>

# 国内版官方 deb，区域判定被改成固定 mainland-cn：不使用登录态或区域标记切换 API。
# 应用整体安装在独立 /opt 前缀，命令名 kimi-code-cn，与国际版可并存。

pkgname=kimi-code-cn-bin
pkgver=1.7.1
pkgrel=2
_appname='Kimi Code'
_prefix='/opt/kimi-code-cn'
pkgdesc='Kimi Code Desktop, mainland China build pinned to the China API'
arch=('x86_64')
url='https://code.kimi.com/'
license=('LicenseRef-proprietary')
depends=(
  'gtk3'
  'alsa-lib'
  'mesa'
  'libnotify'
  'nss'
  'libxss'
  'libxtst'
  'libsecret'
  'at-spi2-core'
  'xdg-utils'
)
makedepends=('asar' 'nodejs')
options=('!strip' '!debug')

source=(
  "KimiCode-${pkgver}-linux-amd64.deb::https://code.kimi.com/kimi-code/desktop/binaries/${pkgver}/KimiCode-${pkgver}-linux-amd64.deb"
  'patch-region.js'
  'kimi-code-cn.sh'
  'kimi-code-cn.desktop'
  'kimi-code-cn-16.png'
  'kimi-code-cn-22.png'
  'kimi-code-cn-24.png'
  'kimi-code-cn-32.png'
  'kimi-code-cn-48.png'
  'kimi-code-cn-64.png'
  'kimi-code-cn-128.png'
  'kimi-code-cn-256.png'
  'kimi-code-cn-512.png'
)
noextract=("KimiCode-${pkgver}-linux-amd64.deb")
sha256sums=(
  '2e2ee281cecc46fd0728c9e14afca49008fac783761742f39c11e5d36a307bf2'
  '9e3570916fcb938223ad4fa0f83cda7a9d54f7c4ebc671a9d201085a805ee080'
  'cd3a8e58ee3e369d19b17e1bf4d6ac9bdaa490f2994a2936a17910d3a81b7ab6'
  '85d85fd09213f93b5f05b36b366fa0198015ac37b6050b4e2779c4e33fbfd8c3'
  '65a2e072d0124126366fcf31e66d1a3c812b62f6b466dae946362a4c256f6719'
  'be52824f99e36d936c67de5749a2d5800831b9e84e5e5bdc3e115d1cb82965fb'
  '38515928481ea6a6cd8983ba1299ad434acfbde0d867755ba43af3cb373458a5'
  '0ac7ee5b20676899625eb2e42d444d768a9d6b781060403bda555fa77b243049'
  '202d0a8b26179d18836671465166996dc6650dc3d60ead552d158302f2b547cb'
  'a20da98cbc7059ceecb1f6f66fdfdc4e6fd9e706904b65b20094dae0240bd9b1'
  'caf39d9b8aabad343d22e0076a5c4194d7b2f7b0ad559cacf2561a56bb0e8eb5'
  '1eca9dfb870702b093f24c53015e439672dd5ae3ab2fe050d84bf2f186c5d41d'
  '9299081ace7d119a1dd74924cb598330ef0e0bea531eb49e5db63ea739cb39fc'
)

prepare() {
  local _deb="${srcdir}/KimiCode-${pkgver}-linux-amd64.deb"

  rm -rf "${srcdir}/deb" "${srcdir}/payload" "${srcdir}/asar" \
    "${srcdir}/app.asar"
  mkdir -p "${srcdir}/deb" "${srcdir}/payload"

  bsdtar -xf "${_deb}" -C "${srcdir}/deb"
  for _member in "${srcdir}"/deb/data.tar.*; do
    bsdtar -xf "${_member}" -C "${srcdir}/payload"
  done

  asar extract "${srcdir}/payload/opt/${_appname}/resources/app.asar" \
    "${srcdir}/asar"
  node "${srcdir}/patch-region.js" "${srcdir}/asar" mainland-cn kimi-code-app-cn
  asar pack "${srcdir}/asar" "${srcdir}/app.asar"

  # 确认补丁确实落到了唯一的区域判定函数上。
  grep -rqF 'return{region:`mainland-cn`,source:`env`}' "${srcdir}/asar/out"
  # 国内版使用自己的自定义协议，避免与国际版抢 kimi-code:// 的默认处理程序。
  # 1.6.0 起该常量在语句中以逗号续接，断言只比对常量本身。
  grep -rqF '`kimi-code-cn`' "${srcdir}/asar/out"
}

package() {
  install -dm755 "${pkgdir}/opt"
  cp -a "${srcdir}/payload/opt/${_appname}" "${pkgdir}${_prefix}"

  # 可执行文件改名，让 Electron 以 kimi-code-cn 作为 WM_CLASS，
  # 与国际版的 kimi-code 区分开，任务栏不会合并两版窗口。
  mv "${pkgdir}${_prefix}/kimi-code" "${pkgdir}${_prefix}/kimi-code-cn"

  install -Dm644 "${srcdir}/app.asar" "${pkgdir}${_prefix}/resources/app.asar"
  # 上游自动更新会覆盖打过补丁的 asar，这里移除更新源配置。
  rm -f "${pkgdir}${_prefix}/resources/app-update.yml"

  # 上游 postinst 在禁用 user namespace 时依赖 setuid 的 chrome-sandbox。
  chmod 4755 "${pkgdir}${_prefix}/chrome-sandbox"

  install -Dm755 "${srcdir}/kimi-code-cn.sh" "${pkgdir}/usr/bin/kimi-code-cn"
  install -Dm644 "${srcdir}/kimi-code-cn.desktop" \
    "${pkgdir}/usr/share/applications/kimi-code-cn.desktop"
  local _size
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/kimi-code-cn-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/kimi-code-cn.png"
  done

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "${_prefix}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  ln -s "${_prefix}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
