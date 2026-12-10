# Maintainer: ooxxcc <chinazp1@gmail.com>
pkgname=alma-server-bin
pkgver=0.4.2373
pkgrel=1
pkgdesc="Headless Alma server: the full Alma agent backend without the desktop window, used from phone, browser or terminal, repackaged from the official Linux release"
arch=('x86_64' 'aarch64')
url="https://alma.now/"
license=('LicenseRef-Proprietary')
# Self-contained bundle (Node.js, native modules, bun, uv, Go server); stripping breaks it
options=('!strip' '!debug')
# Slim build (SLIM): drop components not needed for phone relay / terminal / API.
#   SLIM=1: drop browser UI + tool runtimes (web/bun/uv/lark-cli/rtk) → ~423M
#   SLIM=2: relay core only (bin+go) → ~44M; Node bridges degrade, server keeps serving
# Default full build — the AUR release stays the canonical complete bundle.
SLIM="${SLIM:-0}"
install="alma-server-bin.install"

source=('alma-server@.service' 'alma-server.service' 'systemd.md')
sha256sums=('cfe6ac2e4224992c2b00e884acbf53212b1e1b5c7d487ae38a652439a847463d'
            'd16dfa30083605f37a38d1e9d48b781eaf444b4e68a4e47c8d15b14b9c07fe72'
            '34128d3c99bc66810ef84208323189049fe8b152a30e5240a685ee6418a2040c')

source_x86_64=("alma-server-${pkgver}-linux-x64.tar.gz::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/alma-server-${pkgver}-linux-x64.tar.gz")
source_aarch64=("alma-server-${pkgver}-linux-arm64.tar.gz::https://github.com/yetone/alma-releases/releases/download/v${pkgver}/alma-server-${pkgver}-linux-arm64.tar.gz")

sha256sums_x86_64=('f805ef7fb10b86478a24bdec5369f74752597c46570eaff708106cc0d5e5218a')
sha256sums_aarch64=('07554fc88d07eeb1dc3d7938e485be157d215504e965f44aed5a97cc39c69075')

package() {
    local _suffix
    case "$CARCH" in
        x86_64)  _suffix=x64 ;;
        aarch64) _suffix=arm64 ;;
    esac

    # Upstream canonical layout: the whole self-contained tree lives in
    # /opt/alma-server. bin/alma-server is a sh launcher that resolves its own
    # real path (readlink -f), so the /usr/bin symlink follows the bundle.
    install -dm755 "${pkgdir}/opt"
    cp -a "${srcdir}/alma-server-${pkgver}-linux-${_suffix}" "${pkgdir}/opt/alma-server"
    install -d "${pkgdir}/usr/bin"
    ln -s /opt/alma-server/bin/alma-server "${pkgdir}/usr/bin/alma-server"

    # 可选瘦身：手机 relay / 终端 CLI / API 无需浏览器 UI 与工具运行时（实测启动无缺失）
    if [[ "$SLIM" -ge 1 ]]; then
        rm -rf "${pkgdir}/opt/alma-server/resources/web"                "${pkgdir}/opt/alma-server/resources/bun"                "${pkgdir}/opt/alma-server/resources/uv"                "${pkgdir}/opt/alma-server/resources/lark-cli"                "${pkgdir}/opt/alma-server/resources/rtk"
    fi
    # SLIM=2: relay core only (bin+go); Node bridges (memory/plugins/MCP/self-update) degrade
    if [[ "$SLIM" -ge 2 ]]; then
        rm -rf "${pkgdir}/opt/alma-server/runtime"                "${pkgdir}/opt/alma-server/lib"                "${pkgdir}/opt/alma-server/resources"
    fi

    install -Dm644 alma-server@.service -t "${pkgdir}/usr/lib/systemd/system"
    install -Dm644 alma-server.service -t "${pkgdir}/usr/lib/systemd/user"
    install -Dm644 systemd.md -t "${pkgdir}/usr/share/doc/alma-server-bin"
}
