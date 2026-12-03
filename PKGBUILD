# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=orca-ide
pkgver=1.4.287
pkgrel=1
pkgdesc="Next-gen IDE for parallel agentic development"
arch=('x86_64' 'aarch64')
url="https://github.com/stablyai/orca"
license=('MIT')
# 同一上游的 AUR 包（deb / rpm / AppImage / 源码构建），全部互斥
conflicts=('orca-ide-bin' 'onorca-bin' 'stably-orca' 'stably-orca-bin' 'stably-orca-git')
# 上游 deb 的 Depends/Recommends 映射；headless 模式（orca serve）依赖 python 与虚拟显示栈
# github-cli：PR 面板与 per-project 账号绑定会 exec `gh`（app.asar 内 gh-exec-file chunk）
depends=('alsa-lib' 'at-spi2-core' 'github-cli' 'gtk3' 'libnotify' 'libsecret' 'libxss' 'libxtst'
         'mesa' 'nss' 'python' 'python-gobject' 'util-linux-libs' 'xdg-utils'
         'xclip' 'xdotool' 'xorg-server-xvfb')
optdepends=('libappindicator-gtk3: system tray indicator support')
options=('!strip' '!debug')

# source 写完整字面 URL：updater 遇到含 shell 变量的 URL 会跳过更新
# （pkgbuild_editor._update_source_field），用 ${pkgver} 模板会让
# update_source_url 静默失效。上游文件名已含版本号，SRCDEST 不会命中
# 旧缓存，故不需要 :: 别名。
# LICENSE 走 main 而非 v${pkgver}：deb 不含上游 MIT 全文，旧 tag 删除会断构建
source=("LICENSE::https://raw.githubusercontent.com/stablyai/orca/main/LICENSE")
source_x86_64=("https://github.com/stablyai/orca/releases/download/v1.4.287/orca-ide_1.4.287_amd64.deb")
source_aarch64=("https://github.com/stablyai/orca/releases/download/v1.4.287/orca-ide_1.4.287_arm64.deb")
b2sums=('fdce4a5f4313d37ca3f4a68dc9c31a242cd7f0fb7eae5a9764b9ca79b9316d328d2374154443338f9addc9134490c95fd1973c79c307d5f228f0f37dd6e3fa45')
b2sums_x86_64=('1a3134b6bac2aac91916e057c26a83f8f7bbb987d54fff26e335a494b7ee0f27ecf0240bf22fea7dae61262e12ba569fa8f48dab977171126a888b2524671b53')
b2sums_aarch64=('dec539ab8d55acd5386478ffd59f12809b244a3fe98cbe55633942c9b53094104e3232b0f1c9add603a6e31b658b1e162a06f153844ad9691cd335e841741daf')

package() {
    bsdtar --no-same-owner -xf data.tar.* -C "${pkgdir}/"

    # orcad-template/targets 与 resources/ripgrep 里是 9 个平台的 node-pty/watcher
    # 原生模块与 rg 二进制，运行时只按 host target 取用（orcad-local-serve-selection-entry），
    # 其余目录纯占体积。x86_64 额外保留 glibc217：glibc 2.17–2.27 主机的降级 target（上游无 arm64 版）。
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

    # koffi 按解释器名判 libc（startsWith("ld-musl-") ? musl : glibc），Arch 只有 glibc
    case "${CARCH}" in
        x86_64)  _musl='musl_x64' ;;
        aarch64) _musl='musl_arm64' ;;
    esac
    rm -rf "${pkgdir}/opt/Orca/resources/node_modules/@koromix/"*"/${_musl}"

    # 上游 postinst 为无 unprivileged user namespace 的主机设置 SUID
    chmod 4755 "${pkgdir}/opt/Orca/chrome-sandbox"

    install -d "${pkgdir}/usr/bin"
    ln -s "/opt/Orca/resources/bin/orca-ide" "${pkgdir}/usr/bin/orca-ide"

    # 上游 .desktop 的 Exec 直指 Electron 主程序；按打包规范改走 /usr/bin 启动器，
    # 避免菜单入口与命令行入口分叉
    sed -i 's|^Exec=.*|Exec=/usr/bin/orca-ide %U|' \
        "${pkgdir}/usr/share/applications/orca-ide.desktop"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    rm -rf "${pkgdir}/usr/share/doc"
}
