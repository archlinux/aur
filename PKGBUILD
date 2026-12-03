# Maintainer: logan_reed <liulingzhang.work@icloud.com>

_ghurl="https://github.com/qingjian-team/qingjian"
pkgname=qingjian-fcitx5-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Offline pinyin input method: local sentence model, wubi and auxiliary codes (Fcitx5 frontend)"
arch=('x86_64')
url="https://qingjian.app"
license=('GPL-3.0-or-later')
# 上游安装脚本要求 python3 在构建期展开随包词库与模型
makedepends=('python')
# gcc-libs：lib/qingjian.so 的 NEEDED 含 libstdc++.so.6 / libgcc_s.so.1（ldd 实测）
depends=('fcitx5' 'openssl-3' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
# 设置程序的图形界面在运行时 dlopen X11 / Wayland 库，不出现在 NEEDED 中；
# 无图形会话时它也不需要，故作为可选依赖
optdepends=('libx11: X11 settings window'
            'libxcursor: X11 cursor themes'
            'libxi: X11 input device handling'
            'libxkbcommon-x11: X11 keyboard layout'
            'wayland: Wayland settings window')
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

# tarball 自带设置程序的 desktop（apps/settings/linux/），直接装上游那份；
# systemd 用户服务 tarball 没有，由本包提供
source=("qingjian-server.service")
source_x86_64=("${_ghurl}/releases/download/v${pkgver}/qingjian-${pkgver}-linux-x86_64.tar.gz")
b2sums=('a8dc61a35fbc91e2767f3823737c693f16393bcabb1d8f30e64c6b433723072f5f2b6e369f4134ea327d2d2554deae52b9704ad25ff0d32f18656b6e7095d9f2')
b2sums_x86_64=('6a24213db9cdb442f28fd69afba318a8934702fddd5e176d9c1855e059ab1fc224ce12e836c4f604e49e667d1536a9788c78d24e81cfedce836ed30a20df3d78')

package() {
    local src="${srcdir}/qingjian-${pkgver}-linux-x86_64"

    # 随包词库与模型直接解开了 237MB：先按 dicts.lock / models.lock 核对缓存的
    # .qjz 与 .tar.gz，再解进 data/generated 与 data/models。缓存命中时离线；
    # 缺失或哈希不符时脚本会回退 gitee/github 镜像下载
    python3 "${src}/tools/release/dicts-fetch.py"
    python3 "${src}/tools/release/models-fetch.py" --platform linux

    # 资源布局与 Server 的 paths::resource_root 对应：其下 assets/ 与 data/generated/
    python3 "${src}/files.py" resources "${pkgdir}/usr/share/qingjian/resources" --root "${src}"

    install -Dm755 "${src}/bin/qingjian-linux-server" "${pkgdir}/usr/bin/qingjian-linux-server"
    install -Dm755 "${src}/bin/qingjian-settings" "${pkgdir}/usr/bin/qingjian-settings"
    install -Dm644 "${src}/lib/qingjian.so" "${pkgdir}/usr/lib/fcitx5/qingjian.so"

    # addon 的 Library 只写模块名，fcitx5 在 /usr/lib/fcitx5/ 下按名查找
    install -Dm644 "${src}/apps/linux/fcitx5/data/addon/qingjian.conf" \
        "${pkgdir}/usr/share/fcitx5/addon/qingjian.conf"
    install -Dm644 "${src}/apps/linux/fcitx5/data/inputmethod/qingjian.conf" \
        "${pkgdir}/usr/share/fcitx5/inputmethod/qingjian.conf"

    local size
    for size in 16 22 24 32 48 64 128 256; do
        install -Dm644 "${src}/assets/icon/linux/hicolor/${size}x${size}/apps/qingjian.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/qingjian.png"
    done

    # desktop 由上游 tarball 提供（Exec=qingjian-settings，裸命令名）
    install -Dm644 "${src}/apps/settings/linux/qingjian-settings.desktop" \
        "${pkgdir}/usr/share/applications/qingjian-settings.desktop"
    install -Dm644 "${srcdir}/qingjian-server.service" \
        "${pkgdir}/usr/lib/systemd/user/qingjian-server.service"

    # 引擎与设置程序都装系统路径；用户服务不默认启用（登录界面等会话不需要），
    # 由 .install 提示用户按需启用
    install -Dm644 "${src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${src}/assets/stroke/LICENSE-CNS11643.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-CNS11643.txt"
    install -Dm644 "${src}/assets/emoji/LICENSE-unicode.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-unicode.txt"
}
