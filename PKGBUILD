# Maintainer: lzsnyy <710080675@qq.com>
_appname=qoder-cn
pkgname="${_appname}-ide"
_pkgname='Qoder IDE'
pkgver=1.45.0
_electronversion=42
pkgrel=1
pkgdesc="面向真实软件开发的 AI 原生 Qoder CN IDE。"
arch=('x86_64')
url="https://qoder.cn"
license=('LicenseRef-custom')
conflicts=('qoder-cn-ide-bin')
depends=(
    "electron${_electronversion}"
    'libxkbfile'
    'nodejs'
    'python'
)
optdepends=(
    'bash'
    'zsh'
)
options=(
    '!emptydirs'
    '!strip'
)
source=(
    "qoder-cn-ide-${pkgver}.rpm::https://qoder-ide-cn.oss-cn-hangzhou.aliyuncs.com/qoder/release/lastest/qoder-cn-ide_${CARCH}.rpm"
    "LICENSE.html"
    "qoder-cn-ide.js"
    "qoder-cn-ide.sh"
    "qoder-cn-ide-512.png"
)
sha256sums=('c84a702a40f6f4135dd2032dd25ffc82f2ab6af68ad38987bab9065380db70bf'
            'd93359b3ca57aec94960975eec23b6412dc8fc0c5b5fcbce57bee0931e01ec61'
            '89bde062376feddc8a297d4a825eb1f1b230bc11643f3f94447ad2287ef51260'
            '9417ba033cfc980d6723978dc5fca100cbec6da78e5494f9e64960e4efec8c21'
            'd673a2722df08b7e96edefdadcf926dc7eebddd23a41ff533c8c85191bdb4733')
pkgver() {
    cat "${srcdir}/.pkgver" 2>/dev/null || echo "${pkgver}"
}
_get_app_dir() {
    find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
        | while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_check_electron_version() {
    local _v=$(strings "$(find "$(_get_app_dir)" -maxdepth 1 -type f \
        -executable -printf '%s %p\n' | sort -nr | head -1 | cut -d' ' -f2-)" \
        | grep -oP 'Electron/\K[0-9]+' | head -1)
    [[ -z "$_v" ]] && { echo -e "\033[1;33mNote: Could not check version.\033[0m"; return; }
    (( _v == _electronversion )) && c=32 || c=31
    echo -e "Electron version: \033[1;${c}m$_v$([[ $c -eq 31 ]] && echo " (expected $_electronversion)")\033[0m"
}
prepare() {
    _check_electron_version
    _flags="$(_get_app_dir)/resources/app/featureFlags.json"
    # Upstream ships exactly one "version" entry here; the extraction below turns
    # into garbage as soon as that changes, so fail loudly instead.
    if [[ "$(grep -c '"version":' "${_flags}")" -ne 1 ]]; then
        echo "ERROR: ${_flags}: expected exactly one version entry" >&2
        return 1
    fi
    grep '"version":' "${_flags}" | awk -F'"version": "' '{print $2}' | awk -F',' '{print $1}' | tr -d '"' > "${srcdir}/.pkgver"
    if [[ ! -s "${srcdir}/.pkgver" ]]; then
        echo "ERROR: could not extract the application version from featureFlags.json" >&2
        return 1
    fi
    if [[ "$(<"${srcdir}/.pkgver")" != "${pkgver}" ]]; then
        echo "ERROR: featureFlags.json version '$(<"${srcdir}/.pkgver")' != pkgver ${pkgver}" >&2
        return 1
    fi
    sed -i -e "
        s/@electronversion@/${_electronversion}/g
        s/@appname@/qoder-cn-ide/g
    " "${srcdir}/qoder-cn-ide.sh" "${srcdir}/qoder-cn-ide.js"
    # 系统 electron 不认识本包放在 /usr/lib/qoder-cn-ide 下的资源，全靠
    # qoder-cn-ide.js 钩子改写 resourcesPath。启动脚本必须 --require 它、
    # 钩子必须保留改写逻辑，上游改动任一处都会让包静默失去功能，直接让构建失败。
    if ! grep -qF '"${_APPDIR}/qoder-cn-ide.js"' "${srcdir}/qoder-cn-ide.sh" ||
        ! grep -qF 'process.resourcesPath' "${srcdir}/qoder-cn-ide.js"; then
        echo "ERROR: 启动脚本未加载 qoder-cn-ide.js 钩子，或钩子缺少 resourcesPath 重写" >&2
        return 1
    fi
    sed -i "s/\/usr\/share\/qoder-cn-ide\///g" "${srcdir}/usr/share/applications/qoder-cn-ide"*.desktop
    # The launcher we ship lives in /usr/bin, so the rewritten Exec must not keep
    # the upstream /usr/share prefix.
    for _desktop in "${srcdir}/usr/share/applications/qoder-cn-ide"*.desktop; do
        if ! grep -qE '^Exec=qoder-cn-ide([[:space:]]|$)' "${_desktop}"; then
            echo "ERROR: ${_desktop}: Exec does not point at the packaged launcher" >&2
            return 1
        fi
    done
    # "*arm*" would also match real packages such as node_modules/@arms.
    find "$(_get_app_dir)/resources/app" -type d \( -name "*win32*" -o -name "*darwin*" -o -name "*arm64*" \) -exec rm -rf {} +
}
package() {
    install -Dm755 "${srcdir}/qoder-cn-ide.sh" "${pkgdir}/usr/bin/qoder-cn-ide"
    install -Dm755 "${srcdir}/qoder-cn-ide.js" -t "${pkgdir}/usr/lib/qoder-cn-ide"
    cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/qoder-cn-ide/"
    install -Dm644 "${srcdir}/qoder-cn-ide-512.png" "${pkgdir}/usr/share/pixmaps/qoder-cn-ide.png"
    install -Dm644 "${srcdir}/usr/share/applications/qoder-cn-ide"* -t "${pkgdir}/usr/share/applications"
    install -Dm644 "${srcdir}/usr/share/appdata/qoder-cn-ide.appdata.xml" -t "${pkgdir}/usr/share/appdata"
    install -Dm644 "${srcdir}/usr/share/mime/packages/qoder-cn-ide-workspace.xml" -t "${pkgdir}/usr/share/mime/packages"
    [[ -x /usr/bin/bash ]] && install -Dm644 "${srcdir}/usr/share/bash-completion/completions/${_appname}" "${pkgdir}/usr/share/bash-completion/completions/qoder-cn-ide"
    [[ -x /usr/bin/zsh ]] && install -Dm644 "${srcdir}/usr/share/zsh/site-functions/_${_appname}" "${pkgdir}/usr/share/zsh/site-functions/_qoder-cn-ide"
    install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
