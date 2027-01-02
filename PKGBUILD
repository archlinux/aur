# Maintainer: xe5700 <xe5700@users.noreply.github.com>
# Contributor: xuexuejijibaka <337577962+xuexuejijibaka@users.noreply.github.com>
#
# 仓库中的打包脚本、启动器与补丁采用 0BSD 许可证（见 LICENSE）；上游二进制本身
# 沿用其随包附带的 LICENSE.electron.txt 等许可。
#
# 上游：商汤小浣熊 Raccoon Work 官方 Linux 桌面端（Electron，deb 包名 raccoon-ai）。
# 按 AUR 提交准则，预编译二进制重打包的包名加 -bin 后缀：pkgname=xiaohuanxiong-ai-bin。
# 官方 CDN 按版本 + 架构分目录存放 deb（版本化 URL，可复现、历史可追溯），路径含中文，
# 这里写成 percent-encoding：
#   https://sta-volc.xiaohuanxiong.com/office-agent/linux/<x64|arm64>/商汤小浣熊-<ver>-<amd64|arm64>.deb
# 最新版本号由官网下载页背后的版本接口给出（update.py 自动处理，下载同样走该接口给的地址）：
#   https://xiaohuanxiong.com/api/web/client/v1/releases/latest
# 官方发新版后请运行仓库中的 update.py 刷新 pkgver 与校验和。

pkgname=xiaohuanxiong-ai-bin
pkgver=1.3.9
pkgrel=2
pkgdesc="商汤小浣熊 Raccoon Work - AI 办公助手（官方 Linux deb 二进制重打包）"
arch=('x86_64' 'aarch64')
url='https://xiaohuanxiong.com'
license=('0BSD')
# 上游 deb 把应用装在 /opt/商汤小浣熊（中文目录）；本包统一改到 ASCII 的
# /opt/xiaohuanxiong-ai-bin：中文路径在 LANG=C 下会让 bsdtar/makepkg 刷几百行
# "Can't translate pathname ... to UTF-8" 告警，shell 里也不便引用。
# 应用自身路径全部相对可执行文件（resources/、raccoon-ai 脚本里的 readlink），
# 不依赖安装目录名，搬迁不影响功能。
_appdir=xiaohuanxiong-ai-bin
# 上游 deb 的包名（source_* 的落地文件名前缀；与 pkgname 无关）
_debprefix=raccoon-ai
# 由 deb 的 Depends 映射（Debian 包名 -> Arch 包名）：
#   libgtk-3-0→gtk3, libasound2→alsa-lib, libnotify4→libnotify, libnss3→nss,
#   libxss1→libxss, libxtst6→libxtst, xdg-utils→xdg-utils, libatspi2.0-0→at-spi2-core,
#   libuuid1→util-linux-libs, libsecret-1-0→libsecret
# 不再重复声明的：libgbm1 / libwayland-server0 / libexpat1 已由 gtk3 传递满足
# （libgbm.so.1 另由上游自带了 /opt/xiaohuanxiong-ai-bin/libgbm.so.1）。
# 但上游自带的 libgbm.so.1 + libdrm.so.2 在 Arch（Mesa 26.x）上会让 Electron 的 GPU
# 进程段错误，package() 里会把它们删掉、改用系统的（见该处注释），所以这里显式
# 声明 mesa：libgbm.so.1 由 mesa 提供，不能只依赖 gtk3→libglvnd→mesa 的传递关系。
# Recommends libayatana-appindicator3-1 -> 可选依赖 libayatana-appindicator。
depends=('gtk3' 'mesa' 'alsa-lib' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'libsecret')
optdepends=('libayatana-appindicator: 系统托盘图标支持')
provides=('raccoon-ai')
conflicts=('raccoon-ai')
# 重打包类包保持上游文件原样：不剥离符号、不生成 debug 子包
options=('!strip' '!debug')
# 官方 deb 是 ar 归档（内含 control.tar.* 与 data.tar.*）：别让 makepkg 在「释放源码」阶段
# 自动拆一遍（拆出来的文件平铺进 src/，两架构共用 src/ 时会互相覆盖），
# 统一在 package() 里按当前架构的 deb 自己拆
noextract=("${_debprefix}-${pkgver}-amd64.deb" "${_debprefix}-${pkgver}-arm64.deb")
source=('raccoon-ai-launcher.sh')
sha256sums=('99832303bffda005ed07691c3c775986c9a04858279f7b7994cb037b496b516d')
source_x86_64=("${_debprefix}-${pkgver}-amd64.deb::https://sta-volc.xiaohuanxiong.com/office-agent/linux/x64/%E5%95%86%E6%B1%A4%E5%B0%8F%E6%B5%A3%E7%86%8A-${pkgver}-amd64.deb")
source_aarch64=("${_debprefix}-${pkgver}-arm64.deb::https://sta-volc.xiaohuanxiong.com/office-agent/linux/arm64/%E5%95%86%E6%B1%A4%E5%B0%8F%E6%B5%A3%E7%86%8A-${pkgver}-arm64.deb")
sha256sums_x86_64=('79efbd68156eb78c52e90d26f61405c47cdcbdd215d338f8cbca857cd2ffaeb9')
sha256sums_aarch64=('06d9cf8b4ff967600e399b8db91620ec0cdbb55daff4224aea0b8ab5dd8b6ccf')

package() {
    cd "$srcdir"

    local _deb
    case "$CARCH" in
        x86_64)  _deb="${_debprefix}-${pkgver}-amd64.deb" ;;
        aarch64) _deb="${_debprefix}-${pkgver}-arm64.deb" ;;
        *) error "不支持的架构：$CARCH" ;;
    esac

    # deb 是 ar 归档：先取出数据归档再解到 pkgdir。上游两架构的 data.tar.* 压缩格式
    # 不固定（x64 用 gz、arm64 用 xz），所以用通配匹配而不是写死后缀。
    # 内容：/opt/商汤小浣熊（Electron 自包含目录）、hicolor 图标、桌面文件、changelog
    bsdtar -xf "$_deb" --include='data.tar.*'
    bsdtar -x --no-same-owner -C "$pkgdir" -f data.tar.*
    rm -f data.tar.*

    # 上游目录 /opt/商汤小浣熊（含中文）整体搬到 /opt/${_appdir}
    [[ -d "$pkgdir/opt/商汤小浣熊" ]] || error "解包后找不到 opt/商汤小浣熊（上游目录名可能已变）"
    mv "$pkgdir/opt/商汤小浣熊" "$pkgdir/opt/${_appdir}"
    [[ ! -e "$pkgdir/opt/商汤小浣熊" ]] || error "旧中文目录仍存在，搬迁失败"

    # 启动器：保留官方 --ozone-platform=x11 --disable-gpu 默认值，并补齐 GTK 输入法模块
    # （官方 raccoon-ai 只有一行 exec，没有处理 GTK_IM_MODULE）
    install -Dm755 raccoon-ai-launcher.sh "$pkgdir/opt/${_appdir}/raccoon-ai-launcher"

    # 删掉上游自带的旧 libgbm / libdrm。
    #
    # 上游 deb 在应用目录放了一份旧版 libgbm.so.1 + libdrm.so.2，而主二进制带
    # RPATH=$ORIGIN，会优先加载它们。在 Arch 的 Mesa 26.x 上，这套旧库会让 Electron
    # 的 GPU 进程一启动就段错误（dmesg: segfault at 0, ip 0x0000000000000000），
    # 连续 3 次后 Chromium 直接 FATAL: GPU process isn't usable. Goodbye. 进程退出。
    # 删掉后 RPATH 落空，ld 自动改用系统 libgbm / libdrm（由 mesa 依赖提供）。
    rm -f "$pkgdir/opt/${_appdir}"/libgbm.so.1* "$pkgdir/opt/${_appdir}"/libdrm.so.2*

    # 桌面入口改走启动器，同时把上游中文路径换成新目录；
    # 从菜单/文件关联启动时输入法修复同样生效
    local _desktop="$pkgdir/usr/share/applications/raccoon-ai.desktop"
    sed -i "s|^Exec=\"/opt/商汤小浣熊/raccoon-ai\" |Exec=\"/opt/${_appdir}/raccoon-ai-launcher\" |" "$_desktop"
    grep -q "^Exec=\"/opt/${_appdir}/raccoon-ai-launcher\" " "$_desktop" || \
        error "raccoon-ai.desktop 的 Exec 未被替换（上游格式可能已变），请检查 PKGBUILD 的 sed 规则"

    # 命令行入口软链（等价官方 postinst 的 update-alternatives --install ... 100）
    install -d "$pkgdir/usr/bin"
    ln -s "/opt/${_appdir}/raccoon-ai-launcher" "$pkgdir/usr/bin/raccoon-ai"

    # 兜底检查：包装里不应再残留上游中文路径
    if find "$pkgdir" -path "$pkgdir/opt/商汤小浣熊*" -print -quit | grep -q .; then
        error "pkgdir 里仍残留 opt/商汤小浣熊"
    fi
}
