# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=antigravity-server-bin-beta
pkgver=5.0.6_beta.11
pkgrel=1
pkgdesc="Headless web console and API proxy for Antigravity, tracking the upstream beta channel"
arch=('x86_64' 'aarch64')
url="https://github.com/lbjlaq/Antigravity-Manager"
license=('CC-BY-NC-SA-4.0')
# 桌面形态（antigravity-tools-bin）同样安装 /usr/bin/antigravity-server，
# 与本包的启动器抢同一路径；两者是同一上游的不同形态，装一个即可
conflicts=('antigravity-tools-bin' 'antigravity-tools-bin-beta' 'antigravity-tools')
# readelf -d 的实际 NEEDED：libwebkit2gtk-4.1.so.0 与 libjavascriptcoregtk-4.1.so.0
# 都由 webkit2gtk-4.1 提供，libsoup-3.0 由 libsoup3 提供
depends=('cairo' 'gdk-pixbuf2' 'glib2' 'gtk3' 'libsoup3' 'webkit2gtk-4.1')
options=('!strip' '!debug')
install=${pkgname}.install

# preview 是上游的滚动 beta 标签：每次 beta 发布覆盖同名资产，直链固定。
# 资产文件名不含版本号，必须用 :: 别名加版本破除 SRCDEST 缓存；
# URL 保持字面量（不含 shell 变量），updater 才能改写 source 字段。
source=('launcher.sh'
        "${pkgname}.service"
        'LICENSE::https://raw.githubusercontent.com/lbjlaq/Antigravity-Manager/main/LICENSE')
source_x86_64=("antigravity-server-linux-x86_64-${pkgver}-${pkgrel}.tar.gz::https://github.com/lbjlaq/Antigravity-Manager/releases/download/preview/antigravity-server-linux-x86_64.tar.gz")
source_aarch64=("antigravity-server-linux-aarch64-${pkgver}-${pkgrel}.tar.gz::https://github.com/lbjlaq/Antigravity-Manager/releases/download/preview/antigravity-server-linux-aarch64.tar.gz")
b2sums=('c64b92c11bd46d06d0f2d4ec16e4046d459e462ad9b819990fabf905c6a1196cfe719b57d99a5740bee06fb391e7a10dd3b78454e3784baff8fb89b68b0edcfc'
        'cff5666b8695bfa43e89f772b18511a91571d6a07b1292329fa121ea2c86c7b4a73036d6a6e66f1ea7818863a414f9374b4b94d089113ea09724ca6bda45a4b0'
        '8351a96b02edbbc25713357f5a4a1e544ccc251eb54d20840ede5c977301bcf85a56f698522af94b97ce704fc6be71bb0011c02551099acb630f09a9a5d66025')
b2sums_x86_64=('4f28e6f27dabe695f0e0889e182d2a0a8fe5db256e0fcab876cae5cd91fbeac3eff526bccd29264354b40a1757c85bb88a95dca7a8180f6c8ca18b3e87aa1f38')
b2sums_aarch64=('7781a4ca8188499539f9ddc54a5f7b18f6f1b6e3cc2e76f7b9fe0ae3c4ccd811399c93ce107906c46d242ce6b089c4ca63b1a6e7e25d4fbcbcbab6f30bcdab42')

# NOTE: launcher.sh hardcodes /opt/${pkgname}/antigravity-server and its dist/
# If the install layout changes, the launcher script must also be updated.
package() {
    install -d "${pkgdir}/opt/${pkgname}"
    # 上游 tar.gz 顶层就是 antigravity-server 与 dist/，makepkg 已解包到 srcdir
    install -Dm755 "${srcdir}/antigravity-server" \
        "${pkgdir}/opt/${pkgname}/antigravity-server"
    cp -a "${srcdir}/dist" "${pkgdir}/opt/${pkgname}/dist"

    install -Dm755 "${srcdir}/launcher.sh" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${srcdir}/${pkgname}.service" \
        "${pkgdir}/usr/lib/systemd/user/${pkgname}.service"
    install -Dm644 "${srcdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
