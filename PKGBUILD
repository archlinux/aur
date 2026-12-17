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
  '907b089d421f9da90cf1c0a63f63f8e20b7b772761a2d4bb1dc8a5be04f7e70c'
  'a6ae650a0ce1277e22c9626ab1fe42bbe55f4892155565b96d42c41f7088a1e2'
  '56d9b51982ae0133ef8a40ff8832315b58598d0150b4a9fc5d57d8b4fac4ac77'
  '07c437d5663555c6b2c92a0a137fd8ff182bc49fa0441e6c1c86b508a5463078'
  'a1bd067585051cb849ad8597b67910a0265769f0b6f082b7279063e963a90a88'
  '8e892284730efa400b125ca55642a4564e9ec70f7baae18f2325e265a75f406d'
  '5c431c80d026e6f1f7d8331f2ad440c2b2b56e66969843e0d15a0857181c48fb'
  '5b1fdc2f4c9ca690d1f51e2f4a7a203509423d687d1265d4e699493e26f5af16'
  '56ff7e70b38f962b0f9ca30e350af5bd752cd4a5f4933ff05c6ecdaba6eef14a'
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
