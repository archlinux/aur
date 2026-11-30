# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=wechat-devtools-linux
pkgver=2.02.2609250_2
pkgrel=2
# 上游 tag 用 -2（连字符），pkgver 不允许，按 PKGBUILD 规范换下划线；
# 下游 AUR 包用 epoch=2 抬高版本，本包是新包名，不需要
pkgdesc="WeChat DevTools for Linux (miniprogram IDE)"
arch=('x86_64')
url="https://github.com/msojocs/wechat-web-devtools-linux"
license=('LicenseRef-WeChat-DevTools' 'MIT')
# 同一上游的其他打包形态
conflicts=('wechat-devtools' 'wechat-devtools-bin' 'wechat-devtools-git' 'wechat-devtools-appimage')
# libxkbfile：编辑器区键盘布局；openssl-3 与 krb5：nodegit 的 DT_NEEDED（git 面板）；
# libsecret：凭据存储；libxtst/libxss：模拟输入与屏保抑制
depends=('gtk3' 'nss' 'libxkbfile' 'libsecret' 'alsa-lib' 'libxtst' 'libxss' 'openssl-3' 'krb5' 'jq' 'util-linux')
optdepends=('python: Docker 扩展的容器脚本'
            'libappindicator: 系统托盘图标'
            'xdg-utils: 打开外部链接')
options=('!strip' '!debug')

# source 写完整字面 URL：updater 遇到含 shell 变量的 URL 会跳过更新
# （pkgbuild_editor._update_source_field）。URL 里的 tag 与文件名用连字符，
# pkgver 用下划线，两者不能共用模板
source=("wechat-devtools.sh" "wechat-devtools-cli.sh" "wechat-devtools.desktop"
        "wechat-devtools.png" "LICENSE")
source_x86_64=("https://github.com/msojocs/wechat-web-devtools-linux/releases/download/v2.02.2609250-2/WeChat_Dev_Tools_v2.02.2609250-2_x86_64_linux.tar.gz")
b2sums=('1b376459f02d0be2bc4638d431a2b1d2932c9bd8e019a509121760f963ca52bb3bc46b33cea652449bd411736af3464696b4bc0f8f0303ffd4f128c106d24748'
        'a5c1a7fee9a07ea533f16dffa9789598c1cb632ed5df9fb235ab02a33211d6edd032ce8b48c97ae3697f4b0378e8d6906c8cf9cdc7c2307b44fc47ab7d371d36'
        '57edcad90cad871ee139a16415c8b3cca0e4089f3b443d00ec206fff8371199d5c00fcfb24739ce6d13f9d8c61c35220054b4f5e78e8d35abe96e4d89d330c4a'
        '271ad67d8fc7d77f36b1f3e84ec34a1d8b650e2ecbd57fe15fc247f943b0cc2f9a8fd33b9cb3380b8f67a64bbc42dda2af2c8ded0c69721a52d968551724625d'
        'a7d689919bee9c455187992f776801713079768ffe190b9eaa0f1f5fdaf27bec440426987ff43b5fb2e075a90c9afa14b67a783d572ce43af06ace2af3f690bb')
b2sums_x86_64=('c5a26b884e9d70761eea8bb05d2d6c817e3d27c320eebab18e7ee80209ae888493ea1bcd0134be36eb0a7d4a6de9bdbb31da9352172d1246626ce5b6ceb2ee55')

package() {
    local _dst="${pkgdir}/opt/${pkgname}"
    install -d "${_dst}"
    # 上游 tarball 顶层是 WeChat_Dev_Tools_v<tag>_x86_64_linux/，tag 用连字符而
    # pkgver 用下划线；updater 只改 pkgver 不改这里，故从 pkgver 反推。
    # 前缀与包名不同形（大写下划线），不能派生，只能声明。
    # 保持内部层级：启动脚本按 resources/ 与 electron/ 同级定位
    local _upstream="WeChat_Dev_Tools_v${pkgver//_/-}_x86_64_linux"
    cp -a "${_upstream}/." "${_dst}/"

    # adb-win 只在 process.platform === 'win32' 时被引用（app.asar 内 adb-client 的
    # getAdbPath 分支），Linux 上永远取不到
    rm -rf "${_dst}/resources/app.asar.unpacked/bin/adb-win"
    rmdir "${_dst}/resources/app.asar.unpacked/bin" 2>/dev/null || true
    # @swc 的 win32 预编译原生模块，同上
    rm -rf "${_dst}/resources/app.asar.unpacked/node_modules/@swc/core-win32-x64-msvc"

    chmod 4755 "${_dst}/electron/chrome-sandbox"

    install -Dm755 "wechat-devtools.sh" "${pkgdir}/usr/bin/wechat-devtools"
    # CLI GUI handoff must use the same flags, cache lock, and sandbox policy.
    ln -sfnT /usr/bin/wechat-devtools "${_dst}/bin/wechat-devtools"
    install -Dm755 "wechat-devtools-cli.sh" "${pkgdir}/usr/bin/wechat-devtools-cli"
    install -Dm644 "wechat-devtools.desktop" \
        "${pkgdir}/usr/share/applications/${pkgname}.desktop"
    install -Dm644 "wechat-devtools.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/wechat-devtools.png"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${_dst}/electron/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.electron"
    install -Dm644 "${_dst}/electron/LICENSES.chromium.html" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
}
