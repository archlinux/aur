#Maintainer: Silvertuanzi <126318157+silvertuanzi@users.noreply.github.com>
#Contributor: rmbgame<rmb@rmbgame.net>
#Contributor: AigioL<https://github.com/AigioL>
_tag=3.4.0
pkgname=watt-toolkit-bin
pkgdesc=一个开源跨平台的多功能Steam工具箱。
pkgver=${_tag//-/.}
pkgrel=1
arch=('x86_64' 'aarch64')
url=https://steampp.net/
license=('GPL-3.0-only')
provides=('steam++' 'watt-toolkit')
conflicts=('steam++' 'watt-toolkit')
options=('staticlibs' '!strip')
source=(
    'watt-toolkit.desktop'
    'set-cap.hook'
    'watt-toolkit'
    'environment_check.sh')
source_x86_64=("Steam++_${pkgver}_x86_64.tar.gz::https://github.com/BeyondDimension/SteamTools/releases/download/${_tag}/Steam++_v${_tag}_linux_x64_aot.tgz")
source_aarch64=("Steam++_${pkgver}_aarch64.tar.gz::https://github.com/BeyondDimension/SteamTools/releases/download/${_tag}/Steam++_v${_tag}_linux_arm64_aot.tgz")
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')
sha256sums_x86_64=('61db1229b993b87e3627fcee6c688be4b49227a8caab9f2807f407210dec37b5')
sha256sums_aarch64=('515e93db4240b2fa419d35ba01fd2d262941849fdddcd233d1865196fc6dddb8')

package(){
    depends=(
        # runtime
        'libcap' 'nss' 'bash' 'hicolor-icon-theme'
        # programs the app starts by name: pkexec, update-ca-trust, xdg-open
        'polkit' 'ca-certificates-utils' 'xdg-utils'
        # e_sqlite3.so libHarfBuzzSharp.so libSkiaSharp.so
        'glibc'
        # Steam++(libgcc_s.so.1)
        'libgcc'
        # libSkiaSharp.so、libHarfBuzzSharp.so（libstdc++.so.6）
        'libstdc++'
        # NativeAOT globalization/TLS (dotnet 11 supports openssl4)
        'icu' 'krb5' 'openssl' 'ca-certificates'
        # libSkiaSharp.so
        'fontconfig' 'freetype2' 'expat' 'zlib' 'bzip2' 'libpng' 'harfbuzz' 'brotli' 'glib2' 'graphite' 'pcre2'
        # Avalonia X11 backend, loaded by Steam++ itself
        'libx11' 'libxcursor' 'libxext' 'libxfixes' 'libxi' 'libxrandr' 'libice' 'libsm' 'libglvnd' 'dbus')
    optdepends=(
        'steam: need official or flatpak version of steam')

    # See ./src/BD.WTTS.Client.Avalonia.App/BD.WTTS.Client.Avalonia.App.csproj#L8
    local -r _appid=net.steampp.app

    mkdir -p "${pkgdir}/opt/watt-toolkit" "${pkgdir}/usr/bin"
    # Start from 3.3.0, Linux version is a NativeAOT build; keep its top-level layout.
    cp -a --no-preserve=ownership -t "${pkgdir}/opt/watt-toolkit" \
        "${srcdir}/Steam++" "${srcdir}/libHarfBuzzSharp.so" \
        "${srcdir}/libSkiaSharp.so" "${srcdir}/libe_sqlite3.a" \
        "${srcdir}/libe_sqlite3.so" "${srcdir}/modules" \
        "${srcdir}/Icons" "${srcdir}/script"
    # The upstream tarball still has non-standard modes; normalize them.
    find "${pkgdir}/opt/watt-toolkit" -type f -exec chmod 644 {} +
    # Restore the executable bit only on the files that need it.
    chmod 755 "${pkgdir}/opt/watt-toolkit/Steam++"
    find "${pkgdir}/opt/watt-toolkit/script" -type f -name '*.sh' -exec chmod 755 {} +
    find "${pkgdir}/opt/watt-toolkit/modules" -type f -name 'Steam++.*' -exec chmod 755 {} +
    # Strip only the app native libs.
    find "${pkgdir}/opt/watt-toolkit" -type f -name '*.so' -exec strip $STRIP_SHARED {} +
    # The shipped .a archives are build artifacts; strip their symbols too.
    find "${pkgdir}/opt/watt-toolkit" -type f -name '*.a' -exec strip --strip-all {} +
    install -Dm644 "${srcdir}/Icons/Watt-Toolkit.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_appid}.png"
    install -Dm755 "${srcdir}/environment_check.sh" "${pkgdir}/opt/watt-toolkit/script/environment_check.sh"
    install -Dm644 "${srcdir}/set-cap.hook" "${pkgdir}/usr/share/libalpm/hooks/watt-toolkit-set-cap.hook"
    # Named Steam++.desktop and pointing at <appdir>/Steam++.sh
    # Start from 3.4.0, LinuxDesktopAccountActions finds this entry and can add its account-switch actions.
    install -Dm644 "${srcdir}/watt-toolkit.desktop" "${pkgdir}/usr/share/applications/Steam++.desktop"
    # Steam++.sh: launcher name expected by script/init_desktop.sh and LinuxDesktopAccountActions
    install -Dm755 "${srcdir}/watt-toolkit" "${pkgdir}/opt/watt-toolkit/Steam++.sh"
    ln -srfv "$pkgdir/opt/watt-toolkit/Steam++.sh" "$pkgdir/usr/bin/watt-toolkit"
}
