# Maintainer: lajtll
pkgname=pipixiv-bin
pkgver=2.9.2
pkgrel=1
pkgdesc="Cross-platform Pixiv client (Compose Multiplatform) | 全平台第三方 Pixiv 客户端，支持免代理直连、AI 翻译小说与动图导出"
arch=('x86_64')
url="https://github.com/darriousliu/PiPixiv"
license=('Apache-2.0')
options=(!debug)
depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'gtk3' 'libx11' 'libxcb' 'freetype2' 'fontconfig' 'mesa-utils')
source=("PiPixiv-v$pkgver-$CARCH.AppImage::https://github.com/darriousliu/PiPixiv/releases/download/v$pkgver/PiPixiv-v$pkgver-$CARCH.AppImage")
sha256sums=('7e6cff0632156fde406582ae1151058d9ccbf1584f120cd56a1fd6638e764a76')

noextract=("PiPixiv-v$pkgver-$CARCH.AppImage")

prepare() {
    cd "$srcdir"
    rm -rf squashfs-root || true
    chmod +x "PiPixiv-v$pkgver-$CARCH.AppImage"
    ./"PiPixiv-v$pkgver-$CARCH.AppImage" --appimage-extract
    chmod -R u+rwX,go+rX,go-w squashfs-root
}

package() {
    local _appdir="$srcdir/squashfs-root"

    # 1. 安装到 /opt/pipixiv-bin
    install -d "$pkgdir/opt/$pkgname"
    cp -r "$_appdir/." "$pkgdir/opt/$pkgname/"

    # 2. 创建 /usr/bin/PiPixiv 入口
    install -d "$pkgdir/usr/bin"
    if [[ -x "$pkgdir/opt/$pkgname/AppRun" ]]; then
        ln -sf "/opt/$pkgname/AppRun" "$pkgdir/usr/bin/PiPixiv"
    else
        local _bin
        _bin=$(find "$pkgdir/opt/$pkgname" -type f -executable -name "PiPixiv" -print -quit)
        if [[ -z "$_bin" ]]; then
            echo "ERROR: 未在 AppImage 内找到 PiPixiv 可执行文件" >&2
            exit 1
        fi
        ln -sf "${_bin#$pkgdir}" "$pkgdir/usr/bin/PiPixiv"
    fi

    # 3. 安装图标
    install -d "$pkgdir/usr/share/pixmaps"
    local _icon
    _icon=$(find "$pkgdir/opt/$pkgname" -iname "PiPixiv.png" -print -quit)
    [[ -z "$_icon" ]] && _icon=$(find "$pkgdir/opt/$pkgname" -iname "PiPixiv.svg" -print -quit)
    [[ -z "$_icon" ]] && _icon=$(find "$pkgdir/opt/$pkgname" \( -iname "*.png" -o -iname "*.svg" \) -print -quit)
    if [[ -n "$_icon" ]]; then
        cp "$_icon" "$pkgdir/usr/share/pixmaps/pipixiv.${_icon##*.}"
    fi

    # 4. 安装 .desktop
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

    # 5. 安装许可证与 NOTICE（Apache-2.0 合规要求）
    local _lic _notice
    _lic=$(find "$pkgdir/opt/$pkgname" -maxdepth 2 -iname "LICENSE*" -print -quit)
    if [[ -n "$_lic" ]]; then
        install -Dm644 "$_lic" "$pkgdir/usr/share/licenses/$pkgname/$(basename "$_lic")"
    fi
    _notice=$(find "$pkgdir/opt/$pkgname" -maxdepth 2 -iname "NOTICE*" -print -quit)
    if [[ -n "$_notice" ]]; then
        install -Dm644 "$_notice" "$pkgdir/usr/share/licenses/$pkgname/$(basename "$_notice")"
    fi
}