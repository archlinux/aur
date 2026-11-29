# Maintainer: zmr233 <zmr_233@outlook.com>
# wolai 桌面端：上游只发 Electron 22 打的 deb，这里重打包，跑在系统的 electron 上（Arch 的 electron = 当前最新的 electronNN）。
# 新版本看 https://cdn.wostatic.cn/dist/installers/latest-linux.yml ；升级改 pkgver 与 sha256sums。
# - app.asar 里 packages/ 的 process.resourcesPath 换成 /usr/lib/wolai（系统 electron 的 resourcesPath 是它自己的目录）。
#   换之前一处都没有、换之后 app 里别处还有，都让编包失败：上游改了结构，先看再升。
# - 原生模块只有 native-keymap（N-API，换 Electron 版本不用重编；链 libxkbfile）。它的 build/node_gyp_bins 是上游编译时留下的 python3，不装。
# - 启动器 /usr/bin/wolai 读 ~/.config/wolai-flags.conf，一行一个 flag（Wayland、输入法、GPU 等）。
# - desktop：非标准键 Homepage 改成 X-Homepage（desktop-file-validate 才过），加 Name[zh_CN]。
pkgname=wolai
pkgver=1.3.7
pkgrel=1
pkgdesc="我来: docs, notes and collaboration desktop app (upstream deb, runs on system electron)"
arch=('x86_64')
url="https://www.wolai.com"
license=('LicenseRef-custom')
depends=('electron' 'libxkbfile')
makedepends=('asar')
conflicts=('wolai-bin')
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}-x86_64.deb::https://cdn.wostatic.cn/dist/installers/${pkgname}_${pkgver}_amd64.deb"
        "wolai.sh"
        "LICENSE.html")
noextract=("${pkgname}-${pkgver}-x86_64.deb")
sha256sums=('2880934f624b6130f6eaa604e5b7fe6827c452ac7df87ebf43d57a5189758802'
            '920e0866e0e6742e4efa2e6e1130f04dddac87209255b9b378bb64ae0333347e'
            '04b7a1e4cecbadd2e1bc903b3ad518834f93b9b76542bf53fcb18f24faac099c')

prepare() {
    mkdir -p deb
    bsdtar -xOf "${pkgname}-${pkgver}-x86_64.deb" 'data.tar.*' | bsdtar -xf - -C deb
    sed -i -e 's|/opt/wolai/||g' -e 's|^Homepage=|X-Homepage=|' \
        -e '/^Name=/a Name[zh_CN]=我来' deb/usr/share/applications/wolai.desktop
    asar e deb/opt/wolai/resources/app.asar app
    grep -rqF process.resourcesPath app/packages \
        || { echo "app.asar 的 packages/ 里没有 process.resourcesPath：上游改了结构" >&2; return 1; }
    find app/packages -type f -exec sed -i "s|process.resourcesPath|'/usr/lib/wolai'|g" {} +
    ! grep -rlF process.resourcesPath app \
        || { echo "上面这些文件还用 process.resourcesPath：上游改了结构" >&2; return 1; }
    asar p app app.asar
}

package() {
    install -Dm755 wolai.sh "${pkgdir}/usr/bin/wolai"
    install -Dm644 app.asar -t "${pkgdir}/usr/lib/wolai"
    cp -r --no-preserve=ownership deb/opt/wolai/resources/{app.asar.unpacked,buildResources} "${pkgdir}/usr/lib/wolai"
    rm -r "${pkgdir}/usr/lib/wolai/app.asar.unpacked/node_modules/native-keymap/build/node_gyp_bins"
    install -Dm644 deb/usr/share/applications/wolai.desktop -t "${pkgdir}/usr/share/applications"
    local s
    for s in 16x16 32x32 48x48 64x64 128x128 256x256 512x512 1024x1024; do
        install -Dm644 "deb/usr/share/icons/hicolor/${s}/apps/wolai.png" -t "${pkgdir}/usr/share/icons/hicolor/${s}/apps"
    done
    install -Dm644 LICENSE.html -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
