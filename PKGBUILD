# Maintainer: mensylisir <710080675@qq.com>

# 国际版官方 deb，区域判定被改成固定 global：不使用登录态或区域标记切换 API。
# 应用整体安装在独立 /opt 前缀，命令名 kimi-code，与国内版可并存。

pkgname=kimi-code-intl-bin
pkgver=1.7.1
pkgrel=2
_appname='Kimi Code'
_prefix='/opt/kimi-code-intl'
pkgdesc='Kimi Code Desktop, international build pinned to the global API'
arch=('x86_64')
url='https://code.kimi.ai/'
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
conflicts=('kimi-code-desktop-bin')
options=('!strip' '!debug')

source=(
  "KimiCode-${pkgver}-linux-amd64.deb::https://code.kimi.ai/kimi-code/desktop/binaries/${pkgver}/KimiCode-${pkgver}-linux-amd64.deb"
  'patch-region.js'
  'kimi-code-intl.sh'
  'kimi-code-intl.desktop'
  'kimi-code-intl-16.png'
  'kimi-code-intl-22.png'
  'kimi-code-intl-24.png'
  'kimi-code-intl-32.png'
  'kimi-code-intl-48.png'
  'kimi-code-intl-64.png'
  'kimi-code-intl-128.png'
  'kimi-code-intl-256.png'
  'kimi-code-intl-512.png'
)
noextract=("KimiCode-${pkgver}-linux-amd64.deb")
sha256sums=(
  '2e2ee281cecc46fd0728c9e14afca49008fac783761742f39c11e5d36a307bf2'
  '0ae14e3358d32ed99d1651a0455f0c449f05de2a77f62ada6f3156886900d1e3'
  'c33b7ade90a82ea460cecc733cbdfedd8fd59e5ddc8cb01474a4c69f2a99d2c2'
  'c2ce2c7e3267701aa192cae428bf9aebb356402c5bb04131c1d89a361d5f1457'
  'e5f46131a6f5376c1fd614cdec3cad3218597aa4f5f013d2d69913bb7bb0a4b2'
  '799820c6c3725a61339b67f4278705b662eeb6fc183080a3155672b634456de4'
  'baea3eae2abcefd74fd77fde3f5a848ab3cd37c5b7d948153265443e7a0fae7e'
  '3187b0cf690e98c7b92c24ac19e980b42a6d04cd5ad59c8034d39cc429d7649b'
  'bbb4ad65a7a06d7aa24e1f3919405a3bfae2a0a2a7732d36a6c5595cfbb4a263'
  'c333599d0526c776fcd7dcaa20a44a28adbd100fd0ae486773dec55916f9bf11'
  '8af49a0c71c11aae579ecd02ef27ddd141cc71cc040854a36a2bc15c06082566'
  'bfd897d18fc28dedde8449aba6ea6e772b35710f79d865a868fa9334374c908c'
  '031962f688ecfbad517615a4708c620f70331409d5c94bb7bcaaca37b8ee670e'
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
  node "${srcdir}/patch-region.js" "${srcdir}/asar" global kimi-code-app-intl
  asar pack "${srcdir}/asar" "${srcdir}/app.asar"

  # 确认补丁确实落到了唯一的区域判定函数上。
  grep -rqF 'return{region:`global`,source:`env`}' "${srcdir}/asar/out"
}

package() {
  install -dm755 "${pkgdir}/opt"
  cp -a "${srcdir}/payload/opt/${_appname}" "${pkgdir}${_prefix}"

  install -Dm644 "${srcdir}/app.asar" "${pkgdir}${_prefix}/resources/app.asar"
  # 上游自动更新会覆盖打过补丁的 asar，这里移除更新源配置。
  rm -f "${pkgdir}${_prefix}/resources/app-update.yml"

  # 上游 postinst 在禁用 user namespace 时依赖 setuid 的 chrome-sandbox。
  chmod 4755 "${pkgdir}${_prefix}/chrome-sandbox"

  install -Dm755 "${srcdir}/kimi-code-intl.sh" "${pkgdir}/usr/bin/kimi-code"
  install -Dm644 "${srcdir}/kimi-code-intl.desktop" \
    "${pkgdir}/usr/share/applications/kimi-code-intl.desktop"
  local _size
  for _size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "${srcdir}/kimi-code-intl-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/kimi-code-intl.png"
  done

  install -dm755 "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "${_prefix}/LICENSE.electron.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
  ln -s "${_prefix}/LICENSES.chromium.html" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
