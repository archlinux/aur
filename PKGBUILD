# Maintainer: Jasmin <theblazehen@gmail.com>
pkgname=ovrport-bin
pkgver=1.2.4
pkgrel=1
pkgdesc="Patch Quest games to run on Pico and other VR headsets"
arch=('x86_64')
url="https://github.com/ovrport/app"
license=('GPL-3.0-only')
depends=('glibc' 'fontconfig' 'ttf-font' 'libglvnd' 'libx11' 'libxext' 'libxi' 'libxrender' 'libxtst')
optdepends=('java-runtime>=17: ovrport-cli command-line patcher')
provides=('ovrport' 'overport')
conflicts=('ovrport' 'overport')
source=("${pkgname}-${pkgver}.zip::https://github.com/ovrport/app/releases/download/${pkgver}/desktop-linux.zip"
        "${pkgname}-cli-${pkgver}.zip::https://github.com/ovrport/app/releases/download/${pkgver}/cli-jar.zip"
        "ovrport.desktop")
sha256sums=('d9cb516f583afee828c7a1b3708076acf209e5680214810e7045a2860f06e688'
            '2fa77cbe328d17254145b4edab0d266ff4d9002ce2daa341db04103545d2771b'
            '84aeba61906e77d69a15e90ef09624fa37589d9c87a77f1811e3633cfa00c38a')

package() {
    # Install to /opt
    install -dm755 "${pkgdir}/opt"
    cp -a "${srcdir}/app/overport" "${pkgdir}/opt/ovrport"
    
    # Symlink GUI binary
    install -dm755 "${pkgdir}/usr/bin"
    ln -s /opt/ovrport/bin/overport "${pkgdir}/usr/bin/ovrport"
    
    # CLI: upstream's standalone jar on the system Java. The desktop bundle's
    # jlinked runtime has no java launcher and its CLI jar has no Main-Class.
    install -Dm644 "${srcdir}/overportcli-${pkgver}-all.jar" \
        "${pkgdir}/usr/share/java/ovrport/ovrport-cli.jar"
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/ovrport-cli" << 'EOF'
#!/bin/sh
exec java -jar /usr/share/java/ovrport/ovrport-cli.jar "$@"
EOF
    
    # Icon
    install -Dm644 "${pkgdir}/opt/ovrport/lib/overport.png" \
        "${pkgdir}/usr/share/pixmaps/ovrport.png"
    
    # Desktop entry
    install -Dm644 "${srcdir}/ovrport.desktop" \
        "${pkgdir}/usr/share/applications/ovrport.desktop"
}
