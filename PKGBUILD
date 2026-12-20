pkgname=pipixiv-bin
pkgver=2.9.2
pkgrel=1
pkgdesc="Cross-platform Pixiv client (Compose Multiplatform) | 全平台第三方 Pixiv 客户端，支持免代理直连、AI 翻译小说与动图导出"
arch=('x86_64')
url="https://github.com/darriousliu/PiPixiv"
license=('MIT')
options=(!debug)
depends=('glibc' 'gcc-libs' 'glib2' 'gtk3' 'libx11' 'libxcb' 'freetype2' 'fontconfig' 'mesa-utils')
source=("PiPixiv-v$pkgver-x86_64.AppImage::https://github.com/darriousliu/PiPixiv/releases/download/v$pkgver/PiPixiv-v$pkgver-x86_64.AppImage")
sha256sums=('7e6cff0632156fde406582ae1151058d9ccbf1584f120cd56a1fd6638e764a76')

noextract=("PiPixiv-v$pkgver-x86_64.AppImage")

prepare() {
    cd "$srcdir"
    chmod +x "PiPixiv-v$pkgver-x86_64.AppImage"
    ./"PiPixiv-v$pkgver-x86_64.AppImage" --appimage-extract
}

package() {
    local _appdir="$srcdir/squashfs-root"

    # 1. 将解压出的全部文件安装到 /opt/pipixiv-bin
    install -d "$pkgdir/opt/$pkgname"
    cp -a "$_appdir/." "$pkgdir/opt/$pkgname/"

    # 2. 创建 /usr/bin/PiPixiv 入口
    #    优先用 AppImage 标准的 AppRun；若不存在则回退搜索主程序
    install -d "$pkgdir/usr/bin"
    if [[ -x "$pkgdir/opt/$pkgname/AppRun" ]]; then
        ln -sf "/opt/$pkgname/AppRun" "$pkgdir/usr/bin/PiPixiv"
    else
        local _bin
        _bin=$(find "$pkgdir/opt/$pkgname" -name "PiPixiv" -type f -executable -print -quit)
        if [[ -z "$_bin" ]]; then
            error "在 AppImage 内未找到 PiPixiv 可执行文件，请检查解压后的结构"
        fi
        ln -sf "${_bin#$pkgdir}" "$pkgdir/usr/bin/PiPixiv"
    fi

    # 3. 安装图标到 /usr/share/pixmaps
    install -d "$pkgdir/usr/share/pixmaps"
    local _icon
    _icon=$(find "$pkgdir/opt/$pkgname" \( -name "*.png" -o -name "*.svg" \) -print -quit)
    if [[ -n "$_icon" ]]; then
        cp "$_icon" "$pkgdir/usr/share/pixmaps/pipixiv.${_icon##*.}"
    fi

    # 4. 安装 .desktop 文件
    install -d "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/pipixiv.desktop" << EOF
[Desktop Entry]
Name=PiPixiv
Comment=Pixiv Client
Exec=/usr/bin/PiPixiv
Icon=pipixiv
Terminal=false
Type=Application
Categories=Graphics;
StartupWMClass=PiPixiv
EOF
}