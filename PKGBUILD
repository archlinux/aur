# Maintainer: ZCode-CE <https://github.com/Zcode-CE/Zcode-CE/issues>
# 直接安装社区版 CI 的 pacman 包，沿用随包 Electron。
pkgname=zcode-ce-bin
_pkgname=ZCode-CE
# 只跟随已有 pacman 资产的稳定版；pkgver 不允许连字符。
_upstream_ver=4.2.0-ce.1.fix.1
_upstream_tag="v${_upstream_ver}"
pkgver=${_upstream_ver//-/.}
pkgrel=1
pkgdesc="ZCode 的开源社区版：移除遥测、保留官方服务权益、开源文档与桌面自动化能力"
arch=('x86_64')
url="https://github.com/Zcode-CE/Zcode-CE"
license=('Apache-2.0')
# 依赖与包内 .PKGINFO 的 depend 列表一致（由 electron-builder 依据 Electron 运行时算出）。
# 本包自带 Electron，因此不依赖 electronNN。
depends=(
    'gtk3'
    'nss'
    'libxss'
    'libxtst'
    'libnotify'
    'alsa-lib'
    'mesa'
    'xdg-utils'
)
# chrome-sandbox 的 setuid 位只能在安装后设置，见 zcode-ce-bin.install。
install=zcode-ce-bin.install
# 产物已由上游构建与体积审计，不需要本地 strip。
options=('!strip')

source=(
    "${pkgname}-${pkgver}.pkg.tar.zst::https://github.com/Zcode-CE/Zcode-CE/releases/download/${_upstream_tag}/${_pkgname}-${_upstream_ver}-linux-x64.pkg.tar.zst"
)
sha256sums=('922a28139b6e0c2e82fd4b8e72561a365472f8075e4f10cdaf672fa5eeb52597')

package() {
    # 源就是我们自己的 pacman 包：直接解到 ${pkgdir} 即可，不需要再打包一次。
    # 解包会把 opt/ 与 usr/share/ 下的文件（含 .desktop 与 hicolor 图标）原样落地。
    tar -xf "${srcdir}/${pkgname}-${pkgver}.pkg.tar.zst" -C "${pkgdir}" \
        --exclude=.PKGINFO --exclude=.INSTALL --exclude=.MTREE --exclude=.BUILDINFO

    # 上游包的 .INSTALL 会创建 /usr/bin/zcode-ce 软链并处理 chrome-sandbox 权限，
    # 但那个 .INSTALL 不随包内容复制（它是源包的元数据，不是文件）。这里补上可执行入口：
    install -d "${pkgdir}/usr/bin"
    ln -sf "/opt/${_pkgname}/zcode-ce" "${pkgdir}/usr/bin/zcode-ce"

    # chrome-sandbox 的 setuid 位**不能**在这里设：makepkg 打包时会规范化权限并剥离
    # setuid，chmod 4755 不会进入最终包（实测新包仍是 755）。它改由 .install 的
    # post_install 处理，与上游 .deb 包的做法一致。
}
