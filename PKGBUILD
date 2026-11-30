# Maintainer: Eddie.website <maintainer@eddie.website>
# Based on work by Uncle Hunto <unclehunto äτ ÝãΗ00 Ð0τ ÇÖΜ> and Beini <bane aτ iki dot fi>


pkgname=eddie-ui
pkgver=2.27.3
pkgrel=1
pkgdesc='Eddie - VPN tunnel - UI'
arch=('x86_64' 'aarch64')
url=https://eddie.website
license=('GPL-3.0-or-later')
depends=(mono curl openvpn sudo polkit libnotify libayatana-appindicator libayatana-indicator)
optdepends=('stunnel: VPN over SSL' 'openssh: VPN over SSH')
makedepends=(git cmake 'dotnet-runtime>=10' 'dotnet-sdk>=10' mono-msbuild mono desktop-file-utils)
provides=('eddie-ui')
conflicts=('airvpn' 'airvpn-beta-bin' 'airvpn-git' 'eddie-ui-git')
install=eddie-ui.install
source=('https://github.com/AirVPN/Eddie/archive/2.27.3.tar.gz')
sha256sums=('1d07fa0d05991f227bbb155b20000875b6c038db2ffb919813e20e36464a3cf7')
options=('!strip') # Incompatible with net10

LINE="l"


ARCH=$CARCH
RID=linux-$CARCH
if [ "$RID" = "linux-x86_64" ]; then
  ARCH=x64
  RID=linux-x64
elif [ "$RID" = "linux-aarch64" ]; then
  RID=linux-arm64
fi

build() {  

  CONFIG=Release  

  cd "Eddie-$pkgver"

  # CLI
  if true; then    

    chmod +x src/App.CLI.Linux/postbuild.sh
    chmod +x src/Lib.Platform.Linux.Native/build.sh

    cd "src/App.CLI.Linux/"

    dotnet publish App.CLI.Linux.net10.csproj --configuration ${CONFIG} --runtime ${RID} --self-contained true -p:PublishTrimmed=true -p:EnableCompressionInSingleFile=true    

    cd "../../"
  fi

  # UI
  if [ "ui" = "ui" ]; then
    if [ "$LINE" = "u" ]; then
        mkdir -p src/App.UI.Linux/bin
        g++ \
          src/App.UI.Linux/src/main.cpp \
          src/App.UI.Linux/src/appgtk.cpp \
          src/App.UI.Linux/src/iapplinux.cpp \
          src/Lib.UI/src/iappposix.cpp \
          src/Lib.UI/src/iapp.cpp \
          -std=c++17 \
          -o src/App.UI.Linux/bin/eddie-ui \
          -Wl,--as-needed \
          $(pkg-config --cflags --libs gtk+-3.0 ayatana-appindicator3-0.1 webkit2gtk-4.1) \
          -Wl,--enable-new-dtags,-rpath,'$ORIGIN'

        strip -S --strip-unneeded src/App.UI.Linux/bin/eddie-ui
        chmod a+x src/App.UI.Linux/bin/eddie-ui
    elif [ "$LINE" = "l" ]; then

        # Note: x64 in path hardcoded, correct, net4 build are CIL      
        
        export TERM=xterm # Fix Mono bug "Magic number is wrong".
        TARGETFRAMEWORK="v4.8"; # Mono does not support TargetFrameworkVersion v4.8.1.
        RULESETPATH="src/ruleset/norules.ruleset"
        SOLUTIONPATH="src/App.Forms.Linux//App.Forms.Linux.sln"
        
        # clean temporary files from net10 compilation above, otherwise throw 'Your project does not reference ".NETFramework,Version=v4.8"'
        rm -rf "src/Lib.Core/bin"
        rm -rf "src/Lib.Core/obj"
        rm -rf "src/Lib.Platform.Linux/bin"
        rm -rf "src/Lib.Platform.Linux/obj"
        
        # msbuild is available when monodevelop is installed (reccomended)
        # xbuild is available when mono-complete is installed (deprecated)        
        msbuild /verbosity:minimal /p:Configuration=${CONFIG} /p:Platform=x64 /p:TargetFrameworkVersion=${TARGETFRAMEWORK} /t:Rebuild "${SOLUTIONPATH}" /p:DefineConstants="EDDIEMONO4LINUX"

        # msbuild/Mono under Linux don't honor the postbuild event, called manually
        "src/App.Forms.Linux/postbuild.sh" "src/App.Forms.Linux/bin/x64/${CONFIG}/" ${ARCH} ${CONFIG}
                
        # mkbundle        
        if [ $ARCH = "x64" ]; then
            MKBUNDLECROSSTARGET="mono-6.8.0-debian-10-x64"
        elif [ $ARCH = "aarch64" ]; then
            MKBUNDLECROSSTARGET="mono-6.6.0-debian-10-arm64"
        else
            MKBUNDLECROSSTARGET="mono-6.8.0-debian-10-${ARCH}"
        fi

        # Issue here, check with 'mkbundle --list-targets'
        #mkdir -p /home/pi/.mono/targets/${MKBUNDLECROSSTARGET}/lib/mono # Not sure if need
        if [[ ! -d ${HOME}/.mono/targets/${MKBUNDLECROSSTARGET} ]]; then
            echo Download mkbundle target. If break here, check with 'mkbundle --list-targets' and fix build.sh MKBUNDLECROSSTARGET
            mkbundle --fetch-target ${MKBUNDLECROSSTARGET}
        fi

        # Update config
        cp ${HOME}/.mono/targets/${MKBUNDLECROSSTARGET}/etc/mono/config src/App.Forms.Linux/bin/x64/Release/mkbundle.config
        sed -i 's/\$mono_libdir\///g' src/App.Forms.Linux/bin/x64/Release/mkbundle.config

        cd src/App.Forms.Linux/bin/x64/Release/

        # aarch64: kernels with 16 KB or 64 KB pages refuse the 4 KB aligned offset of the first embedded file;
        # bundle with a copy of the target whose runtime is padded so that the first file is at 64 KB, then check it.
        MKBUNDLETARGET=(--cross "${MKBUNDLECROSSTARGET}")
        if [ $ARCH = "aarch64" ]; then
            rm -rf "${srcdir}/mkbundle-sdk"
            bash ../../../../../repository/linux_portable/mkbundle/mkbundle-align.sh sdk "${HOME}/.mono/targets/${MKBUNDLECROSSTARGET}" "${srcdir}/mkbundle-sdk"
            MKBUNDLETARGET=(--sdk "${srcdir}/mkbundle-sdk")
        fi

        mkbundle App.Forms.Linux.exe -o eddie-ui "${MKBUNDLETARGET[@]}" --i18n all --config mkbundle.config --library ../../../../../repository/linux_portable/mkbundle/${ARCH}/libMonoPosixHelper.so --library ../../../../../repository/linux_portable/mkbundle/${ARCH}/libgdiplus.so.0 --library /usr/lib/libmono-native.so

        if [ $ARCH = "aarch64" ]; then
            bash ../../../../../repository/linux_portable/mkbundle/mkbundle-align.sh check eddie-ui
            rm -rf "${srcdir}/mkbundle-sdk"
        fi
        cd ../../../../..
    fi    
  fi

  # Generate changelog
  curl "https://eddie.website/changelog/?software=client&format=debian&hidden=yes" -o "changelog"
  gzip -n -9 -f "changelog"
  
  if [ "ui" = "cli" ]; then
    # Generate man
    "src/App.CLI.Linux/bin/Release/net10.0/${RID}/publish/eddie-cli" --path.resources="../../../../../../resources" --help --help.format=man >"eddie-cli.8"
    gzip -n -9 -f "eddie-cli.8"
  fi

}

package() {
  cd "Eddie-$pkgver"  
  
  install -Dm755 "repository/linux_arch/bundle/eddie-ui/usr/bin/eddie-ui" "$pkgdir/usr/bin/eddie-ui"
  
  install -Dm644 "resources/eddie-vpn.txt"       "$pkgdir/usr/share/eddie-ui/eddie-vpn.txt"
  install -Dm644 "resources/manifest.json"       "$pkgdir/usr/share/eddie-ui/manifest.json"
  install -Dm644 "resources/libraries.txt"       "$pkgdir/usr/share/eddie-ui/libraries.txt"
  install -Dm644 "resources/gpl3.txt"       "$pkgdir/usr/share/eddie-ui/gpl3.txt"
  install -Dm644 "resources/cacert.pem"       "$pkgdir/usr/share/eddie-ui/cacert.pem"
  install -Dm644 "resources/iso-3166.json"       "$pkgdir/usr/share/eddie-ui/iso-3166.json"

  install -Dm644 "resources/locales/inv.json"       "$pkgdir/usr/share/eddie-ui/locales/inv.json"

  install -Dm644 "resources/icons/appindicator.png"       "$pkgdir/usr/share/eddie-ui/icons/appindicator.png"
  install -Dm644 "resources/icons/appindicator-gray.png"       "$pkgdir/usr/share/eddie-ui/icons/appindicator-gray.png"
  install -Dm644 "resources/icons/notifyicon.ico"       "$pkgdir/usr/share/eddie-ui/icons/notifyicon.ico"
  install -Dm644 "resources/icons/notifyicon-gray.ico"       "$pkgdir/usr/share/eddie-ui/icons/notifyicon-gray.ico"
  install -Dm644 "resources/icons/icon.png"       "$pkgdir/usr/share/eddie-ui/icons/icon.png"
  install -Dm644 "resources/icons/icon-gray.png"       "$pkgdir/usr/share/eddie-ui/icons/icon-gray.png"

  if [ "$LINE" = "u" ]; then
    mkdir -p "$pkgdir/usr/share/eddie-ui/webui"
    cp -a "resources/webui/." "$pkgdir/usr/share/eddie-ui/webui/"
  fi
  
  install -Dm644 "resources/providers/OpenVPN.json"       "$pkgdir/usr/share/eddie-ui/providers/OpenVPN.json"
  install -Dm644 "resources/providers/WireGuard.json"       "$pkgdir/usr/share/eddie-ui/providers/WireGuard.json"
  install -Dm644 "resources/providers/AirVPN.json"       "$pkgdir/usr/share/eddie-ui/providers/AirVPN.json"

  install -Dm644 "repository/linux_arch/bundle/eddie-ui/usr/share/doc/eddie-ui/copyright"    "$pkgdir/usr/share/doc/eddie-ui/copyright"
  install -Dm644 "repository/linux_arch/bundle/eddie-ui/usr/share/polkit-1/actions/org.airvpn.eddie.ui.elevated.policy" "$pkgdir/usr/share/polkit-1/actions/org.airvpn.eddie.ui.elevated.policy"
  
  install -Dm644 "changelog.gz" "$pkgdir/usr/share/doc/eddie-ui/changelog.gz"

  install -Dm755 "src/App.CLI.Linux/bin/Release/net10.0/${RID}/libLib.Platform.Linux.Native.so" "$pkgdir/usr/lib/eddie-ui/libLib.Platform.Linux.Native.so"
  install -Dm755 "src/App.CLI.Linux/bin/Release/net10.0/${RID}/eddie-cli-elevated" "$pkgdir/usr/lib/eddie-ui/eddie-cli-elevated"
  install -Dm755 "src/App.CLI.Linux/bin/Release/net10.0/${RID}/eddie-cli-elevated-service" "$pkgdir/usr/lib/eddie-ui/eddie-cli-elevated-service"
  install -Dm755 "src/App.CLI.Linux/bin/Release/net10.0/${RID}/publish/eddie-cli" "$pkgdir/usr/lib/eddie-ui/eddie-cli"

  if [ "ui" = "cli" ]; then
    install -Dm644 "eddie-cli.8.gz" "$pkgdir/usr/share/man/man8/eddie-cli.8.gz"
  elif [ "ui" = "ui" ]; then
    if [ "$LINE" = "u" ]; then
      install -Dm755 "src/App.UI.Linux/bin/eddie-ui" "$pkgdir/usr/lib/eddie-ui/eddie-ui"
    elif [ "$LINE" = "l" ]; then
      install -Dm755 "src/App.Forms.Linux.Tray/bin/eddie-tray" "$pkgdir/usr/lib/eddie-ui/eddie-tray"      
      install -Dm755 "src/App.Forms.Linux/bin/x64/Release/eddie-ui" "$pkgdir/usr/lib/eddie-ui/eddie-ui"      
    fi
    
    install -Dm644 "repository/linux_arch/bundle/eddie-ui/usr/share/pixmaps/eddie-ui.png"  "$pkgdir/usr/share/pixmaps/eddie-ui.png"
  fi 

  
  # Unknown if this is need today, 2023-12-12
  if [ "ui" = "ui" ]; then
    ## Fix .desktop file for KDE
    _desktop_session=$(printf "%s" "$DESKTOP_SESSION" | awk -F "/" '{print $NF}')
    if [ "$_desktop_session" = "plasma" ]; then
      msg2 "Installing desktop file for KDE..."
      desktop-file-install -m 644 --set-comment="OpenVPN UI" \
      --dir="$pkgdir/usr/share/applications/" \
      --set-icon="/usr/share/pixmaps/eddie-ui.png" \
      "repository/linux_arch/bundle/eddie-ui/usr/share/applications/eddie-ui.desktop"
    else
      msg2 "Installing desktop file..."
      desktop-file-install -m 644 --set-comment="OpenVPN UI" \
      --dir="$pkgdir/usr/share/applications/" \
      "repository/linux_arch/bundle/eddie-ui/usr/share/applications/eddie-ui.desktop"
    fi
  fi
}

