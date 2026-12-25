# Maintainer: logan_reed <liulingzhang.work@icloud.com>

_ghurl="https://github.com/qingjian-team/qingjian"
pkgname=qingjian-fcitx5-bin
pkgver=0.4.2
pkgrel=1
pkgdesc="Offline pinyin input method: local sentence model, wubi and auxiliary codes (Fcitx5 frontend)"
arch=('x86_64')
url="https://qingjian.app"
license=('GPL-3.0-or-later')
# gcc-libs：lib/qingjian.so 的 NEEDED 含 libstdc++.so.6 / libgcc_s.so.1（ldd 实测）
# 设置程序使用内置渲染引擎（bamboo-slip / cosmic-text），不读取 fontconfig，仅按固定路径
# 加载字体；Arch 下界面字体与中文分别对应 noto-fonts（NotoSans-Regular）与 noto-fonts-cjk
# （NotoSansCJK-Regular）。缺少界面字体时会以 Render(NoUiFont) 退出，缺少中文字体时无法渲染
# 中文字符。因直接按绝对路径打开，ldd/NEEDED 中不体现，namcap 提示属预期行为。
depends=('fcitx5' 'openssl-3' 'gcc-libs' 'glibc' 'hicolor-icon-theme'
         'noto-fonts' 'noto-fonts-cjk')
# 设置程序运行时 dlopen X11 / Wayland 库，无图形会话时非必需，故列为 optdepends；
# 候选窗彩色 Emoji 按固定路径 /usr/share/fonts/noto/NotoColorEmoji.ttf 加载。
optdepends=('libx11: X11 settings window'
            'libxcursor: X11 cursor themes'
            'libxi: X11 input device handling'
            'libxkbcommon-x11: X11 keyboard layout'
            'wayland: Wayland settings window'
            'noto-fonts-emoji: Emoji in the candidate window')
# 虚拟名 fcitx5-qingjian 无对应的上游版本号可带
provides=('fcitx5-qingjian')
# AUR 上已有他人维护的 fcitx5-qingjian-bin / fcitx5-qingjian-git（同一上游、
# 同一安装布局），三者互斥：同时安装会写入同名的 /usr/lib/fcitx5/qingjian.so
# 与 qingjian 用户服务
conflicts=('fcitx5-qingjian' 'fcitx5-qingjian-bin' 'fcitx5-qingjian-git')
# debug 包无意义：上游发布的是 stripped 前带 .symtab 的 release 构建，没有 DWARF。
# 不开 !strip：Rust release 二进制与 dlopen 的 .so strip 后仍可用，且省约 5 MB
options=('!debug')
install=qingjian-fcitx5-bin.install

# 自 v0.4.1 起上游不再发布 tar.gz 预编译包，改用主 deb + qingjian-fcitx5 前端 deb；
# 两个 deb 顶层均含 debian-binary / control.tar.* / data.tar.*，必须 noextract 并在
# prepare() 中分目录解包，避免后者覆盖前者。
source_x86_64=(
    "${_ghurl}/releases/download/v${pkgver}/qingjian-${pkgver}-linux-x86_64.deb"
    "${_ghurl}/releases/download/v${pkgver}/qingjian-fcitx5-${pkgver}-linux-x86_64.deb"
)
noextract=(
    "qingjian-${pkgver}-linux-x86_64.deb"
    "qingjian-fcitx5-${pkgver}-linux-x86_64.deb"
)
b2sums_x86_64=(
    'a5f2ba9195445207a3fe38bf0c57767d1461b6a0e0da9255d1a32edfd81d6c05aa2fe691e439390b545bdbca9fdce517c85e2e223c2ef200dd8d946084aec56a'
    'cf11218628d2f345225d43a8523fe3503384b3cbf0a8acbf15ba3db6b2cb87eadfd980ac2f8607b05e64c97515609c9a2824cb873ea3531e9e718e500fcc06cd'
)
prepare() {
    rm -rf "${srcdir}/deb-main" "${srcdir}/deb-fcitx5"
    mkdir -p "${srcdir}/deb-main" "${srcdir}/deb-fcitx5"
    bsdtar -xf "${srcdir}/qingjian-${pkgver}-linux-x86_64.deb" -C "${srcdir}/deb-main"
    bsdtar -xf "${srcdir}/qingjian-fcitx5-${pkgver}-linux-x86_64.deb" -C "${srcdir}/deb-fcitx5"
}

package() {
    local main_root="${srcdir}/deb-main"
    local fcitx5_root="${srcdir}/deb-fcitx5"

    # 主 deb 含 IBus 前端（qingjian-linux-ibus / ibus xml），本包仅打包 Fcitx5 前端，
    # 不安装 IBus 组件，避免引入 ibus 依赖或冗余文件
    bsdtar -xf "${main_root}"/data.tar.* -C "${pkgdir}" \
        --exclude='./usr/bin/qingjian-linux-ibus' \
        --exclude='./usr/share/ibus*' \
        --exclude='./usr/share/doc*'

    # fcitx5 前端 deb 使用 Debian multiarch 路径 /usr/lib/x86_64-linux-gnu/fcitx5/，
    # 在 Arch 上须安装到 /usr/lib/fcitx5/
    local fcitx5_stage="${srcdir}/fcitx5-stage"
    rm -rf "${fcitx5_stage}"
    mkdir -p "${fcitx5_stage}"
    bsdtar -xf "${fcitx5_root}"/data.tar.* -C "${fcitx5_stage}"

    install -Dm644 "${fcitx5_stage}/usr/lib/x86_64-linux-gnu/fcitx5/qingjian.so" \
        "${pkgdir}/usr/lib/fcitx5/qingjian.so"
    install -Dm644 "${fcitx5_stage}/usr/share/fcitx5/addon/qingjian.conf" \
        "${pkgdir}/usr/share/fcitx5/addon/qingjian.conf"
    install -Dm644 "${fcitx5_stage}/usr/share/fcitx5/inputmethod/qingjian.conf" \
        "${pkgdir}/usr/share/fcitx5/inputmethod/qingjian.conf"

    # 版权与许可证文件（deb 内 copyright 位于 /usr/share/doc/）
    local doc_stage="${srcdir}/doc-stage"
    rm -rf "${doc_stage}"
    mkdir -p "${doc_stage}"
    bsdtar -xf "${main_root}"/data.tar.* -C "${doc_stage}" './usr/share/doc/qingjian/copyright'
    install -Dm644 "${doc_stage}/usr/share/doc/qingjian/copyright" \
        "${pkgdir}/usr/share/licenses/${pkgname}/copyright"
    install -Dm644 "${fcitx5_stage}/usr/share/doc/qingjian-fcitx5/copyright" \
        "${pkgdir}/usr/share/licenses/${pkgname}/copyright-fcitx5"
}
