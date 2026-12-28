# Maintainer: MaoYaoTang <maoyaotang@MaoYaoTang>

pkgname=aliyundrive-electron
_pkgname=aliyunpan
pkgver=4.11.0
pkgrel=1
pkgdesc="实测electron46版本运行正常，窗口按钮正常，阿里云盘是一款速度快、不打扰、够安全、易于分享的网盘，你可以在这里存储、管理和探索内容，尽情打造丰富的数字世界。"
arch=('any')
url="https://www.alipan.com/"
license=('CC0-1.0')
depends=(electron)
makedepends=('asar')
provides=("${pkgname%-electron}")
conflicts=('aliyun-adrive-bin' 'aliyunpan-bin' 'aliyunpan-electron')
source=(
    "https://raw.githubusercontent.com/maoyaotang12/electron/refs/heads/master/aliyunpan.zip"
    "${pkgname%-electron}.png"
)
sha512sums=('452ea82fa9ba58e275fc01d72e60ef98c51d464206f2999115503d2209f24cbda74f57f1d02151db1a492cf9ace2d5d008a377d7c95039f83c4464b258cdabbd'
            'ee3b29b0326ccc1463e481d778e34540adc6092a0c3815f2c20fc3cf0109a3789f38453bd479aa09065162d27db7ef922bc471991688d663743e5251d40514ac')

package() {
    cd "${srcdir}"
#    install -Dm755 ${_pkgname}.sh "${pkgdir}/usr/bin/aliyunpan"
    mkdir -p "$pkgdir/usr/bin"
    cat > "$pkgdir/usr/bin/${pkgname%-electron}" <<'EOF'
#!/usr/bin/env bash
# DO NOT EDIT, it's updated in PKGBUILD
exec electron /opt/aliyundrive/aliyundrive.asar --ozone-platform-hint=auto "$@"
EOF
    chmod +x "$pkgdir/usr/bin/${pkgname%-electron}"
    install -Dm644 ${_pkgname}.asar "${pkgdir}/opt/${pkgname%-electron}/${pkgname%-electron}.asar"
#    install -Dm644 ${_pkgname}.desktop "${pkgdir}/usr/share/applications/aliyunpan.desktop"
    mkdir -p "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/${pkgname%-electron}.desktop" <<EOF
[Desktop Entry]
Name=阿里云盘
Comment=阿里云盘客户端
Exec=aliyundrive %U
Icon=aliyundrive
Terminal=false
Type=Application
Categories=Network;
StartupWMClass=aDrive
StartupNotify=true
MimeType=x-scheme-handler/aDrive;
EOF
    install -Dm644 ${pkgname%-electron}.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${pkgname%-electron}.png"
}
