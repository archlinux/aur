# Maintainer: mensylisir <710080675@qq.com>
#
# 官方 Linux AppImage（jpackage 打包的 Kotlin/Compose 应用，自带 JRE 在
# usr/lib/runtime）。之所以另建 -appimage-bin 而不是复用 AUR 的 zedsecure-bin：
# deb 自带的 desktop 没有 StartupWMClass（GNOME 任务栏不归组），且那边把命令
# 名装成了 zedsecure-bin。这里用 AppImage 内的 desktop（带
# StartupWMClass=zedsecure-ZedSecure），命令统一为 zedsecure。
# 两个包都装 /opt/zedsecure，因此互斥。

pkgname=zedsecure-appimage-bin
pkgver=3.3.0
pkgrel=1
pkgdesc='Multi-protocol VPN client: Xray, sing-box, Tor, WireGuard, OpenConnect (official Linux AppImage)'
arch=('x86_64' 'aarch64')
url='https://github.com/CluvexStudio/ZedSecure'
license=('AGPL-3.0')
depends=(
  'alsa-lib'
  'brotli'
  'expat'
  'fontconfig'
  'freetype2'
  'gcc-libs'
  'glibc'
  'glu'
  'libbsd'
  'libglvnd'
  'libmd'
  'libpng'
  'libx11'
  'libxcb'
  'libxext'
  'libxi'
  'libxrender'
  'libxtst'
  'xdg-utils'
  'zlib'
)
conflicts=('zedsecure-bin')
options=('!strip' '!debug')
_img_x86_64="ZedSecure-${pkgver}-x86_64.AppImage"
_img_aarch64="ZedSecure-${pkgver}-aarch64.AppImage"
source=("LICENSE::https://raw.githubusercontent.com/CluvexStudio/ZedSecure/v${pkgver}/LICENSE")
source_x86_64=("${_img_x86_64}::https://github.com/CluvexStudio/ZedSecure/releases/download/v${pkgver}/${_img_x86_64}")
source_aarch64=("${_img_aarch64}::https://github.com/CluvexStudio/ZedSecure/releases/download/v${pkgver}/${_img_aarch64}")
noextract=("${_img_x86_64}" "${_img_aarch64}")
sha256sums=('8486a10c4393cee1c25392769ddd3b2d6c242d6ec7928e1414efff7dfb2f07ef')
sha256sums_x86_64=('262ac0e1e85fc1b6d5add942857ef2c1c4bcb987c2a43642c46bec42b509801a')
sha256sums_aarch64=('fa803139327392f68e23e6c777c7adb7dfb5cffc1e24903942763d58139ec991')

prepare() {
    local _img _expect

    case "${CARCH}" in
        x86_64)  _img="${srcdir}/${_img_x86_64}";  _expect='x86-64' ;;
        aarch64) _img="${srcdir}/${_img_aarch64}"; _expect='ARM aarch64' ;;
        *) echo "error: unsupported CARCH ${CARCH}" >&2; return 1 ;;
    esac

    rm -rf "${srcdir}/squashfs-root"
    chmod +x "${_img}"
    if ! ( cd "${srcdir}" && "${_img}" --appimage-extract >/dev/null ); then
        echo 'error: AppImage extraction failed' >&2
        return 1
    fi

    local _root="${srcdir}/squashfs-root" _f
    for _f in usr/bin/ZedSecure usr/lib/runtime usr/lib/app zedsecure.desktop zedsecure.png; do
        if [[ ! -e "${_root}/${_f}" ]]; then
            echo "error: extracted AppImage lacks ${_f}" >&2
            return 1
        fi
    done

    # 双架构共用一个 PKGBUILD，先确认解出来的确实是当前架构的 jpackage 入口。
    if ! file -b "${_root}/usr/bin/ZedSecure" | grep -q "${_expect}"; then
        echo "error: usr/bin/ZedSecure 不是 ${_expect}，AppImage 与架构不符" >&2
        return 1
    fi

    # deb 版 desktop 缺这一项，GNOME 下窗口图标不归组；AppImage 版有，别丢。
    if ! grep -qx 'StartupWMClass=zedsecure-ZedSecure' "${_root}/zedsecure.desktop"; then
        echo 'error: zedsecure.desktop 缺少 StartupWMClass=zedsecure-ZedSecure' >&2
        return 1
    fi

    # squashfs 目录是 0700，不归一化的话普通用户进不去 /opt。
    chmod -R a+rX "${_root}"

    # jpackage 的 launcher 用相对路径找 ../lib/runtime，保持 usr/bin + usr/lib 结构。
    sed -i -e 's|^Exec=.*|Exec=/usr/bin/zedsecure %U|' \
        -e 's|^Icon=.*|Icon=zedsecure|' "${_root}/zedsecure.desktop"
    if ! grep -qx 'Exec=/usr/bin/zedsecure %U' "${_root}/zedsecure.desktop"; then
        echo 'error: 改写 zedsecure.desktop 的 Exec 失败' >&2
        return 1
    fi
}

package() {
    local _root="${srcdir}/squashfs-root"

    install -dm755 "${pkgdir}/opt/zedsecure" "${pkgdir}/usr/bin" \
        "${pkgdir}/usr/share/applications"
    cp -a "${_root}/." "${pkgdir}/opt/zedsecure/"
    chmod 755 "${pkgdir}/opt/zedsecure"
    rm -f "${pkgdir}/opt/zedsecure/AppRun" "${pkgdir}/opt/zedsecure/.DirIcon"

    ln -s /opt/zedsecure/usr/bin/ZedSecure "${pkgdir}/usr/bin/zedsecure"

    install -Dm644 "${_root}/zedsecure.desktop" \
        "${pkgdir}/usr/share/applications/zedsecure.desktop"
    install -Dm644 "${_root}/zedsecure.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/zedsecure.png"

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
