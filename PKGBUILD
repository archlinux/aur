# Maintainer: 1000Hz <1000Hz radiowave + aur at gmail>
pkgname=btrfs-file-restorer
pkgver=1.0.4
pkgrel=1
pkgdesc="A GUI tool to recover files from damaged and unmountable btrfs filesystem"
arch=('x86_64')
url="https://github.com/dsvi/Btrfs-File-Restorer"
license=('zlib')

depends=(
    'btrfs-progs'            # the app shells out to `btrfs`
    'hicolor-icon-theme'
    # the app-image carries its own jlink runtime; these are the system
    # libraries that runtime and skiko's native library link against
    'alsa-lib' 'brotli' 'bzip2' 'expat' 'fontconfig' 'freetype2' 'glib2'
    'harfbuzz' 'lcms2' 'libjpeg-turbo' 'libpng' 'libx11' 'libxext' 'libxi'
    'libxrender' 'libxtst' 'mesa' 'zlib'
)

# kotlin 2.4.10 has no JDK 27 target yet (it silently falls back to 26 and
# gradle then aborts with "inconsistent JVM-target compatibility"), so the
# build is pinned to JDK 21
makedepends=('jdk21-openjdk')

_gradle_ver=9.7.1

source=(
    "https://github.com/dsvi/Btrfs-File-Restorer/archive/refs/tags/v${pkgver}.tar.gz"
    "https://services.gradle.org/distributions/gradle-${_gradle_ver}-bin.zip"
)
sha256sums=(
    '6bdfaa7a96af77707e781e05a5c1122dd434625ee11f243defbf8e51a5cc3a4e'
    'acd53f1edaf02f1a8ff99879f8a34b302661a057d9b063ae9e35b552f804d20a'
)

build() {
    export JAVA_HOME=/usr/lib/jvm/java-21-openjdk

    cd "Btrfs-File-Restorer-${pkgver}"
    "../gradle-${_gradle_ver}/bin/gradle" \
        --no-daemon --console=plain \
        createDistributable
}

package() {
    cd "Btrfs-File-Restorer-${pkgver}/out/main/app/${pkgname}"

    # jpackage app-image layout: bin/ launcher + lib/ (jars, runtime, natives)
    install -d "${pkgdir}/usr/lib/${pkgname}"
    cp -a bin lib "${pkgdir}/usr/lib/${pkgname}/"

    # launcher symlink; it resolves its own path via /proc/self/exe
    install -d "${pkgdir}/usr/bin"
    ln -s "/usr/lib/${pkgname}/bin/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

    install -d "${pkgdir}/usr/share/icons/hicolor/512x512/apps"
    install -m 644 "lib/${pkgname}.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    install -m 644 "${srcdir}/Btrfs-File-Restorer-${pkgver}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    install -d "${pkgdir}/usr/share/applications"
    cat > "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Btrfs File Restorer
Comment=Restores files from unmountable btrfs filesystem
Exec=/usr/bin/${pkgname}
Icon=${pkgname}
Terminal=false
Categories=Utility;System;
EOF
}
