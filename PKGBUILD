# Maintainer: Michael Schubert <mschu.dev at gmail>
# Contributor: Giulio Guzzinati <guzzinati.giulio at gmail>
pkgname=imagej
pkgver=1.54u
_distver=154
pkgrel=1
epoch=2
pkgdesc="Image manipulation software for scientists"
arch=('any')
url="https://imagej.net"
license=('LicenseRef-Public-Domain' 'LGPL-3.0-or-later')
depends=('java-runtime>=8')
makedepends=('java-environment>=9')
optdepends=('java-environment: compile Java plugins within ImageJ')
source=("https://wsr.imagej.net/distros/cross-platform/ij$_distver.zip"
        "ImageJ-v$pkgver.tar.gz::https://github.com/imagej/ImageJ/archive/refs/tags/v$pkgver.tar.gz"
        "imagej.sh"
        "imagej.desktop"
        "microscope.xpm"
        "LICENSE")
noextract=("ij$_distver.zip")
sha256sums=('f13e6d39ae0ac1e2635347e47d597df43716f68608221b819226559b8efa2450'
            '09f155dbd8207458eb81fb77ef2b45526d66cc8fb571db75405ca4bb94a2a486'
            'c223a3b2437501edd92176f87bbea75d994104e1545eea6c120ef8c774c7114e'
            '799188b0b2cf1dc684dc2f029dbd31a4b44b691b51fd5e42027a994452bc038e'
            'fd1479568b116a276ca1f645589a8e37ccaf767736c6cc0dcec9672225a82572'
            '3e087080e641a38fe499b9192a8ccd6b3b7d507e57f3f32865b9721d7cd6068e')

prepare() {
    # Keep the bundled plugin JARs, but rebuild the standalone plugins
    bsdtar -xf "ij$_distver.zip" --exclude '*.class' --exclude '.DS_Store' \
        ImageJ/plugins ImageJ/macros ImageJ/luts
}

build() {
    cd "$srcdir/ImageJ-$pkgver"
    javac --release 8 -encoding UTF-8 -d classes ij/*.java ij/*/*.java ij/*/*/*.java
    jar cfm "$srcdir/ImageJ/ij.jar" MANIFEST.MF -C classes . \
        IJ_Props.txt functions.html macros -C images .

    cd "$srcdir/ImageJ"
    # Compile beside each source to preserve ImageJ's plugin menu layout
    javac --release 8 -encoding ISO-8859-1 -cp ij.jar plugins/*/*.java
}

package() {
    cd "$srcdir"
    install -dm755 "$pkgdir/usr/share"
    cp -r ImageJ "$pkgdir/usr/share/imagej"
    find "$pkgdir/usr/share/imagej" -type d -exec chmod 755 {} +
    find "$pkgdir/usr/share/imagej" -type f -exec chmod 644 {} +

    install -Dm755 imagej.sh "$pkgdir"/usr/bin/imagej
    install -Dm644 imagej.desktop "$pkgdir"/usr/share/applications/imagej.desktop
    install -Dm644 microscope.xpm "$pkgdir"/usr/share/pixmaps/microscope.xpm
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
