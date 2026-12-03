# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=orca-ide
pkgver=1.4.287
pkgrel=2
pkgdesc="Next-gen IDE for parallel agentic development"
arch=('x86_64' 'aarch64')
url="https://github.com/stablyai/orca"
license=('MIT')
# 同一应用的另一种打包形态装进同一系统后功能重复，装一个即可
conflicts=('orca-ide-bin' 'orca-ade-bin' 'onorca-bin' 'stably-orca' 'stably-orca-bin' 'stably-orca-git')
# headless 模式（orca serve）依赖 python 与虚拟显示栈；PR 面板和账号绑定的代码在 app.asar 内
# 直接 exec `gh`，不经过 shell，故 github-cli 是运行依赖而非可选
depends=('alsa-lib' 'at-spi2-core' 'github-cli' 'gtk3' 'libnotify' 'libsecret' 'libxss' 'libxtst'
         'mesa' 'nss' 'python' 'python-gobject' 'util-linux-libs' 'xdg-utils'
         'xclip' 'xdotool' 'xorg-server-xvfb')
optdepends=('libappindicator-gtk3: system tray indicator support')
options=('!strip' '!debug')

# URL 一旦含 shell 变量，updater 的 update_source_url 会跳过该 source 且不报错
# （pkgbuild_editor._update_source_field），所以写死版本号。上游文件名已带版本号，
# SRCDEST 不会命中旧缓存。LICENSE 取 main 分支：deb 不含 MIT 全文，钉 tag 会在旧 release 删除后断构建
source=("LICENSE::https://raw.githubusercontent.com/stablyai/orca/main/LICENSE")
source_x86_64=("https://github.com/stablyai/orca/releases/download/v1.4.287/orca-ide_1.4.287_amd64.deb")
source_aarch64=("https://github.com/stablyai/orca/releases/download/v1.4.287/orca-ide_1.4.287_arm64.deb")
b2sums=('fdce4a5f4313d37ca3f4a68dc9c31a242cd7f0fb7eae5a9764b9ca79b9316d328d2374154443338f9addc9134490c95fd1973c79c307d5f228f0f37dd6e3fa45')
b2sums_x86_64=('1a3134b6bac2aac91916e057c26a83f8f7bbb987d54fff26e335a494b7ee0f27ecf0240bf22fea7dae61262e12ba569fa8f48dab977171126a888b2524671b53')
b2sums_aarch64=('dec539ab8d55acd5386478ffd59f12809b244a3fe98cbe55633942c9b53094104e3232b0f1c9add603a6e31b658b1e162a06f153844ad9691cd335e841741daf')

package() {
    bsdtar --no-same-owner -xf data.tar.* -C "${pkgdir}/"

    # targets/ 下是全部平台的 node-pty/watcher 原生模块，ripgrep/ 下是各平台的 rg。
    # 运行时只取当前 target（orcad-local-serve-selection-entry 按平台选目录），其余只占体积。
    # x86_64 额外保留 glibc217：glibc 2.17–2.27 主机用的降级 target，上游未出 arm64 版
    local _tpl="${pkgdir}/opt/Orca/resources/orcad-template" _keep _rgarch _t
    case "${CARCH}" in
        x86_64)  _keep='linux-x64-glibc|linux-x64-glibc217' _rgarch='linux-x64' ;;
        aarch64) _keep='linux-arm64-glibc'                  _rgarch='linux-arm64' ;;
    esac
    if [[ -n ${_keep} ]]; then
        for _t in "${_tpl}"/targets/*/; do
            [[ "${_t%/}" =~ /(${_keep})$ ]] || rm -rf "${_t}"
        done
        for _t in "${pkgdir}/opt/Orca/resources/ripgrep"/*/; do
            [[ "${_t%/}" =~ /(${_rgarch}|licenses)$ ]] || rm -rf "${_t}"
        done
    fi

    # koffi 按解释器文件名判定 libc（startsWith("ld-musl-") ? musl : glibc）。
    # Arch 只有 glibc，musl 变体属于其他发行版，删掉不影响本机加载
    case "${CARCH}" in
        x86_64)  _musl='musl_x64' ;;
        aarch64) _musl='musl_arm64' ;;
    esac
    rm -rf "${pkgdir}/opt/Orca/resources/node_modules/@koromix/"*"/${_musl}"

    # 复刻上游 postinst：没有 unprivileged user namespace 的主机靠这个 SUID 位启动渲染进程
    chmod 4755 "${pkgdir}/opt/Orca/chrome-sandbox"

    install -d "${pkgdir}/usr/bin"
    ln -s "/opt/Orca/resources/bin/orca-ide" "${pkgdir}/usr/bin/orca-ide"
    # /usr/bin/orca-ide 是上游 CLI shim：无参数只打印帮助，开窗要 `orca-ide open`，
    # 收到文件或 orca:// URI 时报 Unknown command。桌面菜单必须指向 Electron 主二进制，
    # 它自己处理 %U 参数、单实例和唤醒已运行窗口
    ln -s "/opt/Orca/orca-ide" "${pkgdir}/usr/bin/orca-ide-gui"
    sed -i 's|^Exec=.*|Exec=/usr/bin/orca-ide-gui %U|' \
        "${pkgdir}/usr/share/applications/orca-ide.desktop"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    rm -rf "${pkgdir}/usr/share/doc"
}
