# Maintainer: duanluan
# ZCode Pro — ZCode 桌面版界面增强（不修改客户端文件）
# 依赖 AUR 的 zcode 包提供 ZCode 桌面版本体。

pkgname=zcode-pro
pkgver=1.18.0
pkgrel=1
pkgdesc="ZCode 桌面版增强包：壁纸引擎、皮肤主题等三十余项增强，不修改客户端文件"
arch=(any)
license=(Apache)
depends=('zcode')
optdepends=('nodejs>=22: 使用系统 Node 运行启动器（缺省复用 ZCode 内置运行时，无需安装 Node）')
makedepends=()
url="https://github.com/duanluan/zcode-pro"
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('e184fb8c650efeabe6b5d7048b2e14bbf901844a29b7504000f24e5d54bea173')
install=zcode-pro.install  # 装后检测并提示清理 ~/.local 下的手动安装残留
options=('!strip')

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 bin/zcode-pro        "${pkgdir}/usr/lib/${pkgname}/bin/zcode-pro"
  install -Dm644 cli.mjs              "${pkgdir}/usr/lib/${pkgname}/cli.mjs"
  install -Dm644 dist/inject.js       "${pkgdir}/usr/lib/${pkgname}/dist/inject.js"
  # helper.mjs 用 ../../hooks/stop-hook.mjs 找它（Stop hook：回合停下时判定要不要自动继续）
  install -Dm644 hooks/stop-hook.mjs  "${pkgdir}/usr/lib/${pkgname}/hooks/stop-hook.mjs"
  # 桌面宠物的工具级 hook 转发脚本（helper 用 ../../hooks/pet-hook.mjs 登记）
  install -Dm644 hooks/pet-hook.mjs   "${pkgdir}/usr/lib/${pkgname}/hooks/pet-hook.mjs"
  install -Dm644 src/host/*.mjs       -t "${pkgdir}/usr/lib/${pkgname}/src/host/"
  # helper.mjs 静态 import 这个子目录，缺了启动即报 ERR_MODULE_NOT_FOUND
  install -Dm644 src/host/session-import/*.mjs -t "${pkgdir}/usr/lib/${pkgname}/src/host/session-import/"
  # Pierce 模块及内置提示词/模板（helper.mjs 静态 import src/host/pierce/*.mjs）
  cp -R src/host/pierce "${pkgdir}/usr/lib/${pkgname}/src/host/pierce"
  # 桌面宠物：宠物应用文件与内置宠物包（helper 从 src/host/../../assets/pets 找）
  install -d "${pkgdir}/usr/lib/${pkgname}/src/pet-app" "${pkgdir}/usr/lib/${pkgname}/assets"
  cp -R src/pet-app/. "${pkgdir}/usr/lib/${pkgname}/src/pet-app/"
  cp -R assets/pets "${pkgdir}/usr/lib/${pkgname}/assets/pets"
  install -Dm644 LICENSE              "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/bin"
  ln -s "/usr/lib/${pkgname}/bin/zcode-pro" "${pkgdir}/usr/bin/zcode-pro"
  # 应用菜单快捷方式：点“ZCode Pro”即带增强启动 ZCode（图标复用 zcode 包的 Icon=zcode）
  install -Dm644 packaging/zcode-pro.desktop "${pkgdir}/usr/share/applications/zcode-pro.desktop"
  sed -i 's|@bindir@|/usr/bin|' "${pkgdir}/usr/share/applications/zcode-pro.desktop"
  # Linux 下 zcode-pro 会自动探测 /opt/ZCode/zcode（AUR zcode 包安装位置）
}
