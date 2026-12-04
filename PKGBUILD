# Maintainer: Demitrius Belai <demitriusbelai at gmail dot com>

pkgname=anycubicslicernext-bin
pkgver=2.0.0.7
pkgrel=1
pkgdesc="Anycubic Slicer is an open source slicer for FDM printers"
arch=('x86_64')
url="https://github.com/ANYCUBIC-3D/AnycubicSlicer"
_url_source="https://cdn-platform-slicer.anycubicloud.com/prod"
license=("AGPL-3.0")
depends=('webkit2gtk-4.1' 'libxml2-legacy' 'libbsd' 'gtk3' 'zlib' 'wayland' 'libglvnd'
    'gst-plugins-base' 'gst-plugins-good' 'gst-libav' 'dbus' 'libsoup3')

source=("${_url_source}/pool/main/a/anycubicslicernext/AnycubicSlicerNext_linux-v2.0.0.7-20261126040754.deb"
    "https://archive.ubuntu.com/ubuntu/pool/main/i/icu/libicu74_74.2-1ubuntu3_amd64.deb"
    "https://archive.ubuntu.com/ubuntu/pool/main/libs/libselinux/libselinux1_3.5-2ubuntu2_amd64.deb"
    "AnycubicSlicerNext.sh"
    "acnext-workbench-fix.c"
    "acnext-login-render-fix.c")

noextract=("${source[@]##*/}")

sha256sums=('fd6c63718b6dc8aee080562f5697e47570fb6b36db1bd703620a7ddae69713a2'
    'd29c97a21a3e3254731cfac186e4d4e611e5e67d2c9a0430f6acfbd9acaefa2e'
    'c0fe6dfac61d458f3e65c4a2bf6a920030a97d2429e33d0b405a8c4a63ef2864'
    '70fd1e49504f375c6e0712c5feaa89fc719b4fd8d898b57628a6815db3de5530'
    '2f0f4a7183f4f261478ab86edfa0ab5ca497f6f47665674ddf4196b0c125df3c'
    'fb4b335f9c416ef28f3bad608e7b7ed057e29831f707751bc39d8a793e387832')

prepare() {
    [ -d AnycubicSlicerNext ] && rm -r AnycubicSlicerNext
    mkdir AnycubicSlicerNext
    pushd AnycubicSlicerNext
    packagename=$(basename "${source[0]}")
    ar x "../$packagename"
    bsdtar -xf data.tar.gz
    popd

    [ -d libicu74 ] && rm -r libicu74
    mkdir libicu74
    pushd libicu74
    ar x ../libicu74_74.2-1ubuntu3_amd64.deb
    bsdtar -xf data.tar.zst
    popd

    [ -d libselinux1 ] && rm -r libselinux1
    mkdir libselinux1
    pushd libselinux1
    ar x ../libselinux1_3.5-2ubuntu2_amd64.deb
    bsdtar -xf data.tar.zst
    popd
}

build() {
    sed -i 's@Icon=/usr/share/AnycubicSlicerNext/resources/images/AnycubicSlicer.png@Icon=/opt/AnycubicSlicerNext/resources/images/AnycubicSlicer.png@' \
        AnycubicSlicerNext/usr/share/applications/AnycubicSlicer.desktop
    gcc -shared -fPIC -O2 -o acnext-workbench-fix.so acnext-workbench-fix.c -ldl
    gcc -shared -fPIC -O2 $(pkg-config --cflags webkit2gtk-4.1) \
        -o acnext-login-render-fix.so acnext-login-render-fix.c -ldl
}

package() {
    mkdir -p "${pkgdir}/opt/AnycubicSlicerNext/resources"
    mkdir -p "${pkgdir}/opt/AnycubicSlicerNext/usr/bin"
    mkdir -p "${pkgdir}/opt/AnycubicSlicerNext/lib"
    install -Dm755 AnycubicSlicerNext/usr/bin/AnycubicSlicerNext "${pkgdir}/opt/AnycubicSlicerNext/usr/bin/AnycubicSlicerNext"
    pushd AnycubicSlicerNext/usr/share/AnycubicSlicerNext/resources/
    find . -type f -exec install -Dm644 "{}" "${pkgdir}/opt/AnycubicSlicerNext/resources/{}" \;
    popd
    pushd AnycubicSlicerNext/usr/lib
    find . -type f -exec install -Dm644 "{}" "${pkgdir}/opt/AnycubicSlicerNext/lib" \;
    popd
    install -Dm644 libicu74/usr/lib/x86_64-linux-gnu/libicui18n.so.74 "${pkgdir}/opt/AnycubicSlicerNext/lib/libicui18n.so.74"
    install -Dm644 libicu74/usr/lib/x86_64-linux-gnu/libicuuc.so.74 "${pkgdir}/opt/AnycubicSlicerNext/lib/libicuuc.so.74"
    install -Dm644 libselinux1/usr/lib/x86_64-linux-gnu/libselinux.so.1 "${pkgdir}/opt/AnycubicSlicerNext/lib/libselinux.so.1"
    install -Dm644 AnycubicSlicerNext/usr/share/applications/AnycubicSlicer.desktop "${pkgdir}/usr/share/applications/AnycubicSlicer.desktop"
    install -Dm644 acnext-workbench-fix.so "${pkgdir}/opt/AnycubicSlicerNext/lib/acnext-workbench-fix.so"
    install -Dm644 acnext-login-render-fix.so "${pkgdir}/opt/AnycubicSlicerNext/lib/acnext-login-render-fix.so"
    install -Dm755 AnycubicSlicerNext.sh "${pkgdir}/usr/bin/AnycubicSlicerNext"
}
