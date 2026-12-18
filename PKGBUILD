# Maintainer: duanluan
# ZCode Pro — ZCode 桌面版界面增强（不修改客户端文件）
# 依赖 AUR 的 zcode 包提供 ZCode 桌面版本体。

pkgname=zcode-pro
pkgver=1.16.0
pkgrel=1
pkgdesc="ZCode 桌面版增强包：壁纸引擎、皮肤主题等三十余项增强，不修改客户端文件"
arch=(any)
license=(Apache)
depends=('zcode')
optdepends=('nodejs>=22: 使用系统 Node 运行启动器（缺省复用 ZCode 内置运行时，无需安装 Node）')
makedepends=()
url="https://github.com/duanluan/zcode-pro"
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('73623bd600136813a34b1431bbed5a3e822340df1c246b44346d4752a2678ff3')
install=zcode-pro.install  # 装后检测并提示清理 ~/.local 下的手动安装残留
options=('!strip')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 bin/zcode-pro        "${pkgdir}/usr/lib/${pkgname}/bin/zcode-pro"
  install -Dm644 cli.mjs              "${pkgdir}/usr/lib/${pkgname}/cli.mjs"
  install -Dm644 dist/inject.js       "${pkgdir}/usr/lib/${pkgname}/dist/inject.js"
  # helper.mjs 用 ../../hooks/stop-hook.mjs 找它（Stop hook：回合停下时判定要不要自动继续）
  install -Dm644 hooks/stop-hook.mjs  "${pkgdir}/usr/lib/${pkgname}/hooks/stop-hook.mjs"
  install -Dm644 src/host/*.mjs       -t "${pkgdir}/usr/lib/${pkgname}/src/host/"
  # helper.mjs 静态 import 这个子目录，缺了启动即报 ERR_MODULE_NOT_FOUND
  install -Dm644 src/host/session-import/*.mjs -t "${pkgdir}/usr/lib/${pkgname}/src/host/session-import/"
  install -Dm644 LICENSE              "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/bin/zcode-pro" "${pkgdir}/usr/bin/zcode-pro"
  # 应用菜单快捷方式：点“ZCode Pro”即带增强启动 ZCode（图标复用 zcode 包的 Icon=zcode）
  install -Dm644 packaging/zcode-pro.desktop "${pkgdir}/usr/share/applications/zcode-pro.desktop"
  sed -i 's|@bindir@|/usr/bin|' "${pkgdir}/usr/share/applications/zcode-pro.desktop"
  # Linux 下 zcode-pro 会自动探测 /opt/ZCode/zcode（AUR zcode 包安装位置）
}
