# Maintainer: MaoYaoTang <maoyaotang@gmail.com>

pkgname=huawei-cloud-electron
pkgver=1.0.9
pkgrel=2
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
)
sha512sums=('ca23c26a02543326c6af97e9e601de53f38c09b45fdaa674252e6dce87f3e1364e15c6ffc1262dd9a8cb3abedb2bc16a2dd00b75624420f98c7f7da3efcb07d5')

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
Icon=huaweicontacts

[Desktop Action notes]
Name=备忘录
Exec=huawei-cloud --open-notes
Icon=huaweinotes

[Desktop Action contacts]
Name=图库
Exec=huawei-cloud --open-gallery
Icon=huaweigallery

[Desktop Action drive]
Name=云盘
Exec=huawei-cloud --open-drive
Icon=huaweidrive

[Desktop Action finddevice]
Name=查找设备
Exec=huawei-cloud --open-finddevice
Icon=huaweifinddevice

[Desktop Action home]
Name=首页
Exec=huawei-cloud --open-home
Icon=huaweihome
EOF

    install -d "$pkgdir/usr/share/pixmaps"
    install -Dm644 *.png "${pkgdir}/usr/share/pixmaps"
}
