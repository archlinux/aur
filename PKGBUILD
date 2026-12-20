# Maintainer: lzsnyy <710080675@qq.com>
pkgname=qoder-agent
_pkgname=Qoder
pkgver=0.6.11
_electronversion=43
pkgrel=1
pkgdesc="Qoder new form, with programming agents as the core engine, from idea to implementation, easy to handle."
arch=('x86_64')
url="https://qoder.com/"
license=('LicenseRef-custom')
conflicts=('qoder')
provides=("qoder=${pkgver}")
depends=(
    "electron${_electronversion}"
    'libsecret'
    'nodejs'
)
makedepends=(
    'asar'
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
    "qoder-${pkgver}.rpm::https://download.qoder.com/qoder-app/releases/${pkgver}/${_pkgname}-linux-${CARCH}.rpm"
    "LICENSE.html"
    "qoder.js"
    "qoder.sh"
)
sha256sums=('a3eb9a1db273ee02ca4a248b5c09e6d1fdb05a41b7c24de980a6a09a2e9e22df'
            'd93359b3ca57aec94960975eec23b6412dc8fc0c5b5fcbce57bee0931e01ec61'
            '40b6fe2dac644f8052fedf84edc90f973942c4cf7d3ab7579d036e6d49c125fe'
            '9417ba033cfc980d6723978dc5fca100cbec6da78e5494f9e64960e4efec8c21')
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
    sed -i -e "
        s/@electronversion@/${_electronversion}/g
        s/@appname@/qoder/g
    " "${srcdir}/qoder.sh" "${srcdir}/qoder.js"
    # 系统 electron 不认识本包放在 /usr/lib/qoder 下的资源，全靠 qoder.js 钩子
    # 改写 resourcesPath。启动脚本必须 --require 它、钩子必须保留改写逻辑，
    # 上游改动任一处都会让包静默失去功能，所以在这里直接让构建失败。
    if ! grep -qF '"${_APPDIR}/qoder.js"' "${srcdir}/qoder.sh" ||
        ! grep -qF 'process.resourcesPath' "${srcdir}/qoder.js"; then
        echo "ERROR: 启动脚本未加载 qoder.js 钩子，或钩子缺少 resourcesPath 重写" >&2
        return 1
    fi
    sed -i "s/\/opt\/${_pkgname}\///g" "${srcdir}/usr/share/applications/qoder.desktop"
    # Upstream lists x-scheme-handler/qoder twice in MimeType. Deduplicate so
    # desktop-file-validate stays quiet and file managers show one association.
    _desktop="${srcdir}/usr/share/applications/qoder.desktop"
    _mime="$(sed -n 's/^MimeType=//p' "${_desktop}" | tr ';' '\n' | awk 'NF && !seen[$0]++' | paste -sd';')"
    sed -i "s|^MimeType=.*|MimeType=${_mime};|" "${_desktop}"
    # The launcher we ship lives in /usr/bin, so the rewritten Exec must not keep
    # the upstream /opt prefix.
    if ! grep -qE '^Exec=qoder([[:space:]]|$)' "${_desktop}"; then
        echo "ERROR: ${_desktop}: Exec does not point at the packaged launcher" >&2
        return 1
    fi
    ( cd "${srcdir}" && asar ef "$(_get_app_dir)/resources/app.asar" package.json )
    grep -oP '"version":\s*"\K[^"]+' "${srcdir}/package.json" > "${srcdir}/.pkgver"
    if [[ ! -s "${srcdir}/.pkgver" ]]; then
        echo "ERROR: could not extract the application version from package.json" >&2
        return 1
    fi
    if [[ "$(<"${srcdir}/.pkgver")" != "${pkgver}" ]]; then
        echo "ERROR: package.json version '$(<"${srcdir}/.pkgver")' != pkgver ${pkgver}" >&2
        return 1
    fi
}
package() {
    install -Dm755 "${srcdir}/qoder.sh" "${pkgdir}/usr/bin/qoder"
    install -Dm644 "${srcdir}/qoder.js" -t "${pkgdir}/usr/lib/qoder"
    install -Dm755 -d "${pkgdir}/usr/lib/qoder/lib"
    cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/qoder/"
    ln -sf "/usr/lib/qoder/app.asar.unpacked/node_modules/@img/sharp-libvips-linux-x64/lib/libvips-cpp.so.8.17.3" \
        "${pkgdir}/usr/lib/qoder/lib/libvips-cpp.so.8.17.3"
    install -Dm644 "${srcdir}/usr/share/applications/qoder.desktop" -t "${pkgdir}/usr/share/applications"
    find "${srcdir}" -type f \( -name "*.png" -o -name "*.svg" \) -path "*share/icons/*" | while read -r _i; do
        _extension="${_i##*.}"
        _icon_path="${_i#*share/icons/}"
        _target_dir="/usr/share/icons/$(dirname "${_icon_path}")"
        install -Dm644 "${_i}" "${pkgdir}${_target_dir}/qoder.${_extension}"
    done
    install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
