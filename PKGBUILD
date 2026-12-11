# Maintainer: @aardbol
pkgname=opensnitch-bin
_pkgname=opensnitch
pkgver=1.8.0
_debrev=1
pkgrel=1
pkgdesc='A GNU/Linux application firewall (prebuilt upstream binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/evilsocket/opensnitch'
license=('GPL-3.0-or-later')
makedepends=('libarchive') # bsdtar, used to unpack the .deb sources
depends=(
    'glibc'
    'hicolor-icon-theme'
    'libnetfilter_queue'
    'libnfnetlink'
    'python'
    'python-grpcio'
    'python-protobuf'
    'python-slugify'
    'python-packaging'
    'python-pyqt6'
    'python-pyinotify'
    'python-notify2'
)
optdepends=(
    'logrotate: logfile rotation'
    'opensnitch-ebpf-module-git: eBPF process monitor (rebuilt for your kernel)'
    'python-pyasn: display network names of IPs'
    'python-qt-material: extra UI themes'
    'qt6-svg: render the SVG application icon'
)
provides=('opensnitch')
conflicts=('opensnitch' 'opensnitch-git')
backup=(
    'etc/logrotate.d/opensnitch'
    'etc/opensnitchd/default-config.json'
    'etc/opensnitchd/system-fw.json'
)
options=('!strip' '!debug')

noextract=('opensnitch-amd64.deb' 'opensnitch-arm64.deb' 'opensnitch-ui.deb')

source=("opensnitch-ui.deb::${url}/releases/download/v${pkgver}/python3-${_pkgname}-ui_${pkgver}-${_debrev}_all.deb")
source_x86_64=("opensnitch-amd64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}-${_debrev}_amd64.deb")
source_aarch64=("opensnitch-arm64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}-${_debrev}_arm64.deb")

sha256sums=('3597e6ae5eedbf706622cd64bddc9649acca165ac1f63a444585dfda5435003d')
sha256sums_x86_64=('9f517926877f07761ca95ec43dc9daefecac582574f9856079e1064be3fa1c8a')
sha256sums_aarch64=('7d80a1f6649d7f132bf19f860823ce9df4bcc86d2a7547ec03381165f76dfb3a')

_extract_deb() {
    local deb="$1" dest="$2" tmp
    tmp=$(mktemp -d)
    bsdtar -xf "$deb" -C "$tmp" data.tar.*
    install -d "$dest"
    bsdtar -xf "$tmp"/data.tar.* -C "$dest"
    rm -rf "$tmp"
}

prepare() {
    local site deb

    case "$CARCH" in
        x86_64)  deb='opensnitch-amd64.deb' ;;
        aarch64) deb='opensnitch-arm64.deb' ;;
    esac

    _extract_deb "$srcdir/$deb" "$srcdir/daemon"
    _extract_deb "$srcdir/opensnitch-ui.deb" "$srcdir/ui"

    # The Debian UI hardcodes Debian's dist-packages location for pyasn's
    # data files. Arch's python-pyasn ships them inside its package tree.
    site=$(python -c 'import site; print(site.getsitepackages()[0])')
    sed -i "s|/usr/lib/python3/dist-packages/data/|${site}/pyasn/data/|g" "$srcdir/ui/usr/lib/python3/dist-packages/opensnitch/utils/__init__.py"
}

package() {
    local site

    install -Dm755 daemon/usr/bin/opensnitchd "$pkgdir/usr/bin/opensnitchd"
    # The Debian unit is named opensnitch.service. Arch and the AUR module expect opensnitchd.service.
    install -Dm644 daemon/lib/systemd/system/opensnitch.service "$pkgdir/usr/lib/systemd/system/opensnitchd.service"
    install -Dm644 daemon/etc/logrotate.d/opensnitch "$pkgdir/etc/logrotate.d/opensnitch"
    install -d "$pkgdir/etc/opensnitchd/rules" "$pkgdir/etc/opensnitchd/tasks"
    install -m644 daemon/etc/opensnitchd/default-config.json \
        daemon/etc/opensnitchd/system-fw.json \
        daemon/etc/opensnitchd/network_aliases.json \
        "$pkgdir/etc/opensnitchd/"

    site=$(python -c 'import site; print(site.getsitepackages()[0])')
    install -d "$pkgdir$site"
    cp -a ui/usr/lib/python3/dist-packages/opensnitch "$pkgdir$site/"

    install -Dm755 ui/usr/bin/opensnitch-ui "$pkgdir/usr/bin/opensnitch-ui"
    install -Dm644 ui/usr/share/applications/opensnitch_ui.desktop "$pkgdir/usr/share/applications/opensnitch_ui.desktop"
    install -Dm644 ui/usr/share/icons/hicolor/48x48/apps/opensnitch-ui.png "$pkgdir/usr/share/icons/hicolor/48x48/apps/opensnitch-ui.png"
    install -Dm644 ui/usr/share/icons/hicolor/64x64/apps/opensnitch-ui.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/opensnitch-ui.png"
    install -Dm644 ui/usr/share/icons/hicolor/scalable/apps/opensnitch-ui.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/opensnitch-ui.svg"
    install -Dm644 ui/usr/share/kservices5/kcm_opensnitch.desktop "$pkgdir/usr/share/kservices5/kcm_opensnitch.desktop"
    install -Dm644 ui/usr/share/metainfo/io.github.evilsocket.opensnitch.appdata.xml "$pkgdir/usr/share/metainfo/io.github.evilsocket.opensnitch.appdata.xml"
}
