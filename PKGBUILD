# Contributor: chenxing <cxcxcxcx AT gmail DOT com>
# Contributor: Michael Burkhard <Michael DOT Burkhard AT web DOT de>
# Contributor: alexmo82 <25396682 AT live DOT it>
# Contributor: Simon Brulhart <simon@brulhart.me>
# Contributor: jooch <jooch AT gmx DOT com>
# Maintainer: tee < teeaur at duck dot com >

pkgname=freefilesync
pkgver=14.14
pkgrel=2
pkgdesc="Folder comparison and synchronization software"
arch=(x86_64)
url="https://freefilesync.org"
license=(LicenseRef-custom)
makedepends=(git)
depends=(curl gdk-pixbuf2 glib2 glibc gtk3 hicolor-icon-theme libgcc libidn2 libstdc++ libssh2 openssl wxwidgets-common wxwidgets-gtk3 zlib)
# must ping the download page first because sometimes downloading *Source.zip will return the download page instead
# must ping the download page first to bypass the occasional cloudflare cache/challenge
# check header: cf-cache-status: BYPASS
_="$(curl -sL --out-null $url/download.php)"
source=(
    "$url/download/FreeFileSync_${pkgver}_Source.zip"
    FreeFileSync.desktop RealTimeSync.desktop gui.patch
)

prepare() {
    msg2 'patching files'
    if [[ $(vercmp $(wx-config --version) 3.3.0) -lt 1 ]]; then
        msg2 'patching wxwidgets 3.3isms'
        patch -p1 < gui.patch
        sed -i '/DisableAutomaticBoundingBoxUpdates/s|^|//|' wx+/dc.h
        sed -i '/soundLog/s|^|//|' FreeFileSync/Source/ui/{batch_status_handler,gui_status_handler,main_dlg}.cpp
        sed -i '/zipLog/s|^|//|' FreeFileSync/Source/localization.cpp wx+/image_resources.cpp 
    else
        # patch darkmode only, see Bugs.txt
        git apply --include=src/wx+/darkmode.h gui.patch
    fi
    # fix Makefiles
    sed -i 's|_$(shell arch)||' FreeFileSync/Source/{Makefile,RealTimeSync/Makefile}
    # fix to use -Wfatal-errors 
    sed -i '/#error/s|^|//|' FreeFileSync/Source/{application.cpp,RealTimeSync/application.cpp}
    # fix glib macro
    sed -i 's|::g_free|g_free|' FreeFileSync/Source/{base/icon_loader.cpp,afs/ftp.cpp} zen/zstring.cpp
    # fix override error and disable loading missing animal.dat file
    sed -i -e's|const override|const|' -e'/animalImg/s|^|//|' FreeFileSync/Source/ui/small_dlgs.cpp
    # disable automatic update check on startup
    sed -i '/Bind\(.*onStartupUpdateCheck\)/s|^|//|' FreeFileSync/Source/ui/main_dlg.cpp 
    # unavailable in libssh2<=1.11.1
    sed -i '/LIBSSH2_ERROR_STORE_OVERFLOW/s|^|//|' libssh2/libssh2_wrap.h
}

build() {
    CXXFLAGS+=" -DMAX_SFTP_READ_SIZE=30000 -DMAX_SFTP_OUTGOING_SIZE=30000"
    if [[ $(vercmp $(wx-config --version) 3.3.0) -lt 1 ]]; then
        CXXFLAGS+=" -DwxInfoDC=wxClientDC -DwxReadOnlyDC=wxDC -DwxSYS_COLOUR_GRIDLINES=wxSYS_COLOUR_BTNFACE"
    fi
    LDFLAGS+=" `pkg-config --libs gtk+-3.0`"
    MAKEFLAGS+=" -s -j`nproc`"

    # tmpPath is required otherwise make will build in /tmp which can fill up and result in RW errors
    make -CFreeFileSync/Source tmpPath="$srcdir/build_ffs"
    make -CFreeFileSync/Source/RealTimeSync tmpPath="$srcdir/build_rts"
}

package() {
    local appdir="$pkgdir/opt/FreeFileSync"
    local docdir="$pkgdir/usr/share/doc/FreeFileSync"

    install -Dm644 -t "$docdir" Bugs.txt
    gzip < Changelog.txt > "$docdir/Changelog.gz"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" License.txt
    install -Dm644 -t "$pkgdir/usr/share/applications" {FreeFileSync,RealTimeSync}.desktop
    cd FreeFileSync/Build
    bsdunzip -q Resources/Icons.zip {FreeFileSync,RealTimeSync}.png -d "$pkgdir/usr/share/icons/hicolor/128x128/apps" 
    install -Dm755 -t "$appdir/Bin" Bin/*
    install -Dm644 -t "$appdir/Resources" Resources/*
    install -dm755 "$pkgdir/usr/bin"
    ln -s /opt/FreeFileSync/Bin/{FreeFileSync,RealTimeSync} "$pkgdir/usr/bin/"
}
b2sums=('0ad2788835fe100eb246e27593cf16bb9331b10c946fe8fb16668b6e7db1a893baa6666cdf3fae2ed536c23a42dca915dd4eaf25420bab29b7354ddd42f8fa65'
        '3a73e4811bca6636a40d8ac07cfd8b0e2151dbf77f2d2eec1605ccd9c53b94c744c6dfa4f720c98a0f84a6a8bda64607d2c45897a9b391c2bc2b7b43e4dbad1a'
        '851494004c3513bd589a577ccbd1435a8749ab8aef687da38041f4513ad5fddb3b10a54171208e9501e92fdeeb0f8391f3aa785926472434d14fca7a83d84cf2'
        'dd3b65eeb1856b53277b41c03eb6a641d26befbdf5c438674f1f110fad34de34585818912a998fe5acd8211ddbc75467ec322eb44a30caee43cd543282e2fabe')
# vim:set sts=0 sw=4 ts=4:
