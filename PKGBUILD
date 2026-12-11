#Maintainer: Silvertuanzi <126318157+silvertuanzi@users.noreply.github.com>
#Contributor: rmbgame<rmb@rmbgame.net>
#Contributor: AigioL<https://github.com/AigioL>
_tag=3.2.0
pkgname=watt-toolkit-bin
pkgdesc=一个开源跨平台的多功能Steam工具箱。
pkgver=${_tag//-/.}
pkgrel=2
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
source_x86_64=("Steam++_${pkgver}_x86_64.tar.gz::https://github.com/BeyondDimension/SteamTools/releases/download/${_tag}/Steam++_v${_tag}_linux_x64.tgz")
source_aarch64=("Steam++_${pkgver}_aarch64.tar.gz::https://github.com/BeyondDimension/SteamTools/releases/download/${_tag}/Steam++_v${_tag}_linux_arm64.tgz")
sha256sums=('50cfc2d50271e97d818004f1777826cedd666a16014bd08b288cdd35e3d47fb1'
            'e23d17e3e81604b3512cd86423bad261065e2f3a575d8304c41971dfab44b97e'
            '7363db04a480f84e0a06de64fd5558fc51b6863f4b50abc05f184deddd20a1d6'
            'da96b337ef8f79f170fb5976dffee4c52ecf5bc842e3dac9d8479a198887b8b1')
sha256sums_x86_64=('56725757e5e0b30164959f28f38966a7d622ace17f10b679e0e16d71a4dadbfc')
sha256sums_aarch64=('57addf1c84af557d8e4ff0f6f0f25250f9434c491c8c186ef21f69df1002a871')

package(){
    depends=(
        # runtime
        'libcap' 'nss' 'bash' 'hicolor-icon-theme'
        # e_sqlite3.so libHarfBuzzSharp.so libSkiaSharp.so
        'glibc'
        # native deps of the bundled .NET runtime and Steam++.Accelerator
        'gcc-libs'
        # other native deps of the bundled .NET runtime
        'icu' 'krb5' 'openssl-3' 'ca-certificates'
        # libSkiaSharp.so
        'fontconfig' 'freetype2' 'expat' 'zlib' 'bzip2' 'libpng' 'harfbuzz' 'brotli' 'glib2' 'graphite' 'pcre2')
    optdepends=(
        'steam: need official or flatpak version of steam'
        'lttng-ust2.12: CoreCLR tracing for the bundled .NET runtime')

    # See ./src/BD.WTTS.Client.Avalonia.App/BD.WTTS.Client.Avalonia.App.csproj#L8
    local -r _appid=net.steampp.app

    mkdir -p "${pkgdir}/opt/watt-toolkit" "${pkgdir}/usr/bin"
    # Keep the upstream layout: start from 3.2.0, the accelerator validates
    # <app>/dotnet/dotnet, <app>/assemblies/Steam++.dll and
    # <app>/modules/Accelerator/Steam++.Accelerator at startup.
    cp -a --no-preserve=ownership -t "${pkgdir}/opt/watt-toolkit" \
        "${srcdir}/assemblies" "${srcdir}/dotnet" "${srcdir}/modules" \
        "${srcdir}/native" "${srcdir}/Icons" "${srcdir}/script"
    # The upstream tarball ships files as 0700; normalize modes.
    find "${pkgdir}/opt/watt-toolkit" -type d -exec chmod 755 {} +
    find "${pkgdir}/opt/watt-toolkit" -type f -exec chmod 644 {} +
    # Restore the executable bit only on the files that need it.
    chmod 755 "${pkgdir}/opt/watt-toolkit/dotnet/dotnet"
    find "${pkgdir}/opt/watt-toolkit/dotnet" -maxdepth 1 -type f -name 'dnx' -exec chmod 755 {} +
    find "${pkgdir}/opt/watt-toolkit/dotnet" -type f -name 'createdump' -exec chmod 755 {} +
    find "${pkgdir}/opt/watt-toolkit/script" -type f -name '*.sh' -exec chmod 755 {} +
    find "${pkgdir}/opt/watt-toolkit/modules" -type f -name 'Steam++.*' -exec chmod 755 {} +
    # Strip only the app native libs, never the bundled runtime
    find "${pkgdir}/opt/watt-toolkit" -type f -name '*.so' ! -path '*/dotnet/*' -exec strip $STRIP_SHARED {} +
    install -Dm644 "${srcdir}/Icons/Watt-Toolkit.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_appid}.png"
    install -Dm755 "${srcdir}/environment_check.sh" "${pkgdir}/opt/watt-toolkit/script/environment_check.sh"
    install -Dm644 "${srcdir}/set-cap.hook" "${pkgdir}/usr/share/libalpm/hooks/watt-toolkit-set-cap.hook"
    install -Dm644 "${srcdir}/watt-toolkit.desktop" "${pkgdir}/usr/share/applications/${_appid}.desktop"
    # Steam++.sh is required by https://github.com/BeyondDimension/SteamTools/issues/3403
    install -Dm755 "${srcdir}/watt-toolkit" "${pkgdir}/opt/watt-toolkit/Steam++.sh"
    ln -srfv "$pkgdir/opt/watt-toolkit/Steam++.sh" "$pkgdir/usr/bin/watt-toolkit"
}
