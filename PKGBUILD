# Maintainer: zmr233 <zmr_233@outlook.com>
# AdsPower Global：上游 .deb 重打包（装在 /opt/AdsPower Global，自带 Electron；界面 JS 与 SunBrowser 内核由它自己下载到 ~/.config/adspower_global）。
# 新版本看 https://www.adspower.com/download 里 linux-x64-global/<版本>/ 的链接；升级改 pkgver 与 sha256sums。
# - /usr/bin/adspower-global 是 exec 真身的 sh；desktop 的 Exec 改成它。
# - chrome-sandbox 保持 0755：Arch 有 user namespace（上游 postinst 也是这么判断的）。
pkgname=adspower-global-bin
pkgver=8.11.17
pkgrel=1
pkgdesc="AdsPower Global antidetect browser, repackaged from the official upstream .deb"
arch=('x86_64')
url="https://www.adspower.com/"
license=('LicenseRef-AdsPower-EULA')
provides=('adspower-global')
conflicts=('adspower-global')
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
  'libcups'
  'libdrm'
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
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libappindicator-gtk3: tray icon support')
options=('!strip' '!debug')
source=("AdsPower-Global-${pkgver}-x64.deb::https://version-v2.adspower.net/software/linux-x64-global/${pkgver}/AdsPower-Global-${pkgver}-x64.deb")
noextract=("AdsPower-Global-${pkgver}-x64.deb")
sha256sums=('54f73da374445ebfa119a2dd85195f1ad37cc80c2abc410d915da6bdc0981424')

package() {
  bsdtar -xOf "AdsPower-Global-${pkgver}-x64.deb" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/adspower-global" <<'EOF'
#!/bin/sh
exec "/opt/AdsPower Global/adspower_global" "$@"
EOF
  # koffi 自带 16 个平台的预编译 .node，x86_64 的 glibc 只加载 linux_x64：别的删掉（约 60M，namcap 也不再报 lib32 依赖）
  local koffi="${pkgdir}/opt/AdsPower Global/resources/app.asar.unpacked/node_modules/koffi/build/koffi"
  [[ -d "${koffi}/linux_x64" ]]
  find "${koffi}" -mindepth 1 -maxdepth 1 -type d ! -name linux_x64 -exec rm -r {} +
  local desktop="${pkgdir}/usr/share/applications/adspower_global.desktop"
  grep -q '^Exec=' "${desktop}"
  sed -i 's|^Exec=.*|Exec=adspower-global %U|' "${desktop}"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -s "/opt/AdsPower Global/LICENSE.electron.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron.txt"
}
