# Maintainer: Zhong Lufan <lufanzhong@gmail.com>

pkgname=huawei-cloud-electron
pkgver=1.0.9
pkgrel=1
pkgdesc="华为云空间-存于云间，尽享精彩."
arch=('any')
url="https://cloud.huawei.com/"
license=('CC0-1.0')
depends=(electron)
makedepends=('asar')
provides=("${pkgname%-electron}")
conflicts=(huaweiyun-electron)
source=(
    "https://raw.githubusercontent.com/maoyaotang12/electron/refs/heads/master/huawei-cloud.tar.gz"
    "${pkgname%-electron}.png"
)
sha512sums=('a15ffe59a229c4cdc125ee5f5fc12373c64fd83e3478f46acff4098ae360ea4c689ac28e42da5e0fe14a55ec59f10de921526525a2a373780be03dbd2ecd1075'
            '66ab4ae2775960a9e8e27bb5ef9f7c598f00e8ee5d2ff49a83f6087cade2bcb18415d40a5afe3e3eabe8420d34951d266bf1a6f77d515d345e6ac5095678594f')

package() {
    cd "${srcdir}"
#    install -Dm755 ${_pkgname}.sh "${pkgdir}/usr/bin/huaweiyun"
    mkdir -p "$pkgdir/usr/bin"
    cat > "$pkgdir/usr/bin/${pkgname%-electron}" <<'EOF'
#!/usr/bin/env bash
# DO NOT EDIT, it's updated in PKGBUILD

exec electron /opt/huawei-cloud/huawei-cloud.asar --ozone-platform-hint=auto --enable-wayland-ime --wayland-text-input-version=3 "$@"
EOF
    chmod +x "$pkgdir/usr/bin/${pkgname%-electron}"

    install -Dm644 ${pkgname%-electron}.asar "${pkgdir}/opt/${pkgname%-electron}/${pkgname%-electron}.asar"
#    install -Dm644 ${_pkgname}.desktop "${pkgdir}/usr/share/applications/huaweiyun.desktop"
    mkdir -p "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/${pkgname%-electron}.desktop" <<EOF
[Desktop Entry]
Categories=Chat;Network;comm;
Comment=华为云空间-存于云间，尽享精彩
Encoding=UTF-8
Exec=huawei-cloud %U
Icon=huawei-cloud
MimeType=
Name=华为云空间
StartupWMClass=huawei-cloud
Terminal=false
Type=Application
Actions=gallery;notes;contacts;drive;finddevice;home;

[Desktop Action gallery]
Name=联系人
Exec=huawei-cloud --open-contacts

[Desktop Action notes]
Name=备忘录
Exec=huawei-cloud --open-notes

[Desktop Action contacts]
Name=图库
Exec=huawei-cloud --open-gallery

[Desktop Action drive]
Name=云盘
Exec=huawei-cloud --open-drive

[Desktop Action finddevice]
Name=查找设备
Exec=huawei-cloud --open-finddevice

[Desktop Action home]
Name=首页
Exec=huawei-cloud --open-home
EOF
    install -Dm644 ${pkgname%-electron}.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-electron}.png"
}
