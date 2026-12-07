# Maintainer: KafCoppelia <k740677208@gmail.com>

# BUILD INSTRUCTIONS:
# 1. Go to https://softwaretools.infineon.com/tools/com.ifx.tb.tool.modustoolboxsetup and login with your Infineon account.
# 2. Click on "Download" and download the current version
# 3. Download the .deb package and place it in the same directory as the PKGBUILD
# 4. Build

_pkgname=ModusToolboxSetup
pkgname=modustoolbox-setup
_pkgver=1.8.1
pkgver=${_pkgver}.1870
pkgrel=1
pkgdesc="The fastest and easiest way to install and update your ModusToolbox environment. Choose the tools, packs and patches you \
    need and add associated packages such as ModusToolbox Machine Learning and ModusToolbox Programming Tools."
arch=('x86_64')
license=("LicenseRef-${pkgname}" 'LGPL-3.0-only')
depends=('dbus' 'fontconfig' 'freetype2' 'glib2' 'krb5' 'libdrm' 'libglvnd' 'libx11'
         'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'unzip' 'wayland' 'xcb-util-cursor'
         'xcb-util-image' 'xcb-util-keysyms' 'xcb-util-renderutil' 'xcb-util-wm'
         'xdg-utils' 'zenity' 'zlib' 'zstd')
optdepends=('gtk3: GTK 3 desktop theme integration'
            'libcups: Qt CUPS printing support')
makedepends=('patchelf')
url="https://softwaretools.infineon.com/tools/com.ifx.tb.tool.modustoolboxsetup"
_source="${_pkgname}Installer_${pkgver}_linux_x64.deb"
_qtver=6.8.3
_qtbase="${_qtver}-0-202503201345qtbase-Linux-RHEL_8_10-GCC-Linux-RHEL_8_10-X86_64.7z"
_qtarchive="$pkgname-qtbase-$_qtver-linux-x86_64.7z"
source=("file://${_source}"
        "$_qtarchive::https://download.qt.io/online/qtsdkrepository/linux_x64/desktop/qt6_683/qt6_683/qt.qt6.683.linux_gcc_64/$_qtbase")
noextract=("$_qtarchive")
sha256sums=('d063ed8380c3371b08acd92c1ada58cdaa5d14335e117ed982bfe7f3f1c2a6e9'
            'd8fe882cae71284a7ca906b70b42840376882fe96f22fce1ba5a7a70ceeec799')
options=('!strip')


prepare() {
    cd "$srcdir"
    bsdtar -xf data.tar.gz
    sed -i 's|/opt/Tools/|/opt/|' "usr/share/applications/ModusToolbox-Setup-${pkgver}.desktop"

    # Keep the vendor TLS libraries paired when Qt loads libssl.
    patchelf --set-rpath '$ORIGIN' "opt/Tools/${_pkgname}/lib/libssl.so.3"

    # The shipped EGLFS and CUPS plugins need two modules from the same Qt build.
    mkdir qtbase
    bsdtar -xf "$_qtarchive" -C qtbase \
        "lib/libQt6Core.so.$_qtver" \
        "lib/libQt6EglFSDeviceIntegration.so.$_qtver" \
        "lib/libQt6PrintSupport.so.$_qtver"
    cmp "qtbase/lib/libQt6Core.so.$_qtver" "opt/Tools/${_pkgname}/lib/libQt6Core.so.$_qtver"
    for library in libQt6EglFSDeviceIntegration libQt6PrintSupport; do
        install -m755 "qtbase/lib/$library.so.$_qtver" "opt/Tools/${_pkgname}/lib/"
        ln -s "$library.so.$_qtver" "opt/Tools/${_pkgname}/lib/$library.so.6"
    done

    mkdir launcher-service
    bsdtar -xf "opt/Tools/${_pkgname}/resources/itb-launcher-service-setup.deb" -C launcher-service data.tar.gz
    bsdtar -xf launcher-service/data.tar.gz -C launcher-service
}

package() {
    local appdir="/usr/lib/$pkgname"
    cp -a "$srcdir/usr" "$pkgdir/"
    cp -a "$srcdir/launcher-service/usr" "$pkgdir/"
    install -d "$pkgdir$appdir" "$pkgdir/opt" "$pkgdir/usr/bin"
    cp -a "$srcdir/opt/Tools/$_pkgname" "$srcdir/launcher-service/opt/LauncherService" "$pkgdir$appdir/"

    # The existing desktop entry and the vendor's service lookup use /opt paths.
    ln -s "..$appdir/$_pkgname" "$pkgdir/opt/$_pkgname"
    ln -s "..$appdir/LauncherService" "$pkgdir/opt/LauncherService"
    ln -s "../lib/$pkgname/LauncherService/idc-launcher-service" "$pkgdir/usr/bin/idc-launcher-service"
    ln -s idc-launcher-service "$pkgdir/usr/bin/itb-launcher-service"

    install -Dm644 "$srcdir/usr/share/doc/ModusToolbox-Setup-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
