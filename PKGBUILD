# Maintainer: chuanshanjia <1845776552@qq.com>

pkgname=next-ai-draw-io-bin
_pkgname=next-ai-draw-io
_dist_name="Next AI Draw.io"
pkgver=0.5.2
_electronversion=45
pkgrel=1
pkgdesc="Next AI Powered Draw.io (Desktop version). Built for system-wide electron."
arch=('x86_64' 'aarch64')
url="https://github.com/DayuanJiang/next-ai-draw-io"
license=('Apache-2.0')
depends=("electron${_electronversion}-bin" 'hicolor-icon-theme')
provides=('next-ai-draw-io')
conflicts=('next-ai-draw-io' 'next-ai-draw-io-bin-autoupdate')
makedepends=('asar')
options=('!strip' '!emptydirs')

source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
source=("${_pkgname}.sh" "LICENSE-${pkgver}::https://raw.githubusercontent.com/DayuanJiang/next-ai-draw-io/v${pkgver}/LICENSE")

sha256sums=('83c45b7af305f75c312c9cf75a08c7b997a2484ebcd31943f1f0ace20457adac'
            'edcc537d7b303d03624347d5047c36772bcc1828e1ae0208096cc94cc58de95e')
sha256sums_x86_64=('0e43b47cca19ad14bb10a275f61fe9a9fb156b6b90c6e7dddcd62abce879eda8')
sha256sums_aarch64=('0e908a1df30c1adbbf54de5a5f3e085e9d5f953cd57046d905e68f56a2e863b6')

prepare() {
    sed -i -e "
        s/@electronversion@/${_electronversion}/g
        s/@appname@/${_pkgname}/g
        s/@runname@/app.asar/g
        s/@options@//g
    " "${srcdir}/${_pkgname}.sh"
    
    # Extract the data archive
    if [ -f "${srcdir}/data.tar.xz" ]; then
        bsdtar -xf "${srcdir}/data.tar.xz"
    elif [ -f "${srcdir}/data.tar.zst" ]; then
        bsdtar -xf "${srcdir}/data.tar.zst"
    else
        error "未找到 deb 的 data.tar.xz/data.tar.zst"
        return 1
    fi

    # Patch the app.asar to use correct resource path
    # The app looks for 'standalone/server.js' in process.resourcesPath
    # When using system electron, process.resourcesPath points to /usr/lib/electron/resources
    # We need to point it to /usr/lib/next-ai-draw-io
    asar e "${srcdir}/opt/${_dist_name}/resources/app.asar" "${srcdir}/app-patched"
    find "${srcdir}/app-patched" -type f -name "*.js" -exec sed -i "s|process.resourcesPath|\"/usr/lib/${_pkgname}\"|g" {} +
    # 原生模块（.node）和被它 dlopen 的 .so 必须解包到 app.asar.unpacked：
    # 打进 asar 时 Electron 会把 .node 复制到临时目录再加载，$ORIGIN 下的 .so 找不到，
    # 实测 sharp 会报 ERR_DLOPEN_FAILED: libvips-cpp.so 找不到。
    asar p --unpack '*.{node,so,so.*}' "${srcdir}/app-patched" "${srcdir}/app.asar"

    # Fix the .desktop file
    sed -i "s|Exec=.*|Exec=${_pkgname} %U|" "${srcdir}/usr/share/applications/${_pkgname}.desktop"
}

package() {
    # Install launcher script
    install -Dm755 "${srcdir}/${_pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname}"
    
    # Install application resources
    local _lib_dir="${pkgdir}/usr/lib/${_pkgname}"
    install -d "${_lib_dir}"
    
    # Use the patched app.asar
    install -Dm644 "${srcdir}/app.asar" "${_lib_dir}/app.asar"

    # 原生模块及其依赖库：0.5.2 起上游把 sharp 等 .node/.so 移到
    # standalone/node_modules（随下面的 standalone 整体拷贝），app.asar 里已无
    # 原生模块，因此 asar pack 不再产出 .unpacked 目录；旧版本仍可能存在。
    if [ -d "${srcdir}/app.asar.unpacked" ]; then
        cp -a "${srcdir}/app.asar.unpacked" "${_lib_dir}/"
    fi
    
    # Copy other resources (standalone server, etc.)
    cp -r "${srcdir}/opt/${_dist_name}/resources/standalone" "${_lib_dir}/"
    cp -r "${srcdir}/opt/${_dist_name}/resources/icon.png" "${_lib_dir}/"
    
    # Install license
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    
    # Install icons and desktop entry
    cp -r "${srcdir}/usr/share/"* "${pkgdir}/usr/share/"
    
    # Fix directory permissions
    find "${pkgdir}/usr" -type d -exec chmod 755 {} +
}
