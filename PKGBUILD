# Maintainer: sylvainb
pkgname=('kesl')
pkgver=12.5.0.1569
_pkgverbuild=${pkgver##*.}
_pkgver=${pkgver%.*}
pkgrel=2
arch=('x86_64')
pkgdesc='Kaspersky Endpoint Security 12.5.0 for Linux'
url='https://support.kaspersky.com/help/KES4Linux/12.5.0/en-US/264264.htm'
license=('custom')
noextract=("kesl_${_pkgver}-${_pkgverbuild}_amd64.deb")
# dpkg: KESL >= 12.5 refuses to start without a package manager it knows (see kesl-arch-helper)
depends=('perl' 'dpkg')
options=("!strip")
conflicts=( 'eea'
            'esets'
            'eea-dkms'
            'eea7-dkms')
install="${pkgname}.install"

#https://www.kaspersky.com/small-to-medium-business-security/downloads/endpoint?utm_content=downloads
source=( "https://products.s.kaspersky-labs.com/endpoints/keslinux10/12.5.0.1569/multilanguage-INT-12.5.0.1569/bea1bdf31c994da9b2ff31980a4c2f44/kesl_12.5.0-1569_amd64.deb"
         "${pkgname}.install"
         "kesl.ini"
         "kesl.start.conf"
         "kesl-arch-helper"
         "kesl-dpkg-stub.conf")
sha256sums=('ad1c5cfd7e14a704a3727e6ae04caec747bde09867805d175f7055bc073382ef'
            'dd9ffc9d25da92507d528db9896caa41321b3acb56b7fe648a4d793bae953e7a'
            '72899f7a8d5c63e1541762603cf6fc1a05a9114c60a529e7b18bac2b334040f1'
            '29efcd166bb0fc5baa5a85dc0f41c6c2e253f6b8fd3ee723862496364281cb4c'
            '733c0d4e56167a804c68316669127969e1c6f2d89b6dcaea850b0ce9000e5c47'
            'd48a7bf4bbcc44ce1f104b1366db4f2ec992890ad137a11d1513455e31a82dc9')

package_kesl() {
    # prepare dirs
    mkdir -p ${pkgdir}/usr/src
    mkdir -p ${pkgdir}/etc/init.d

    # uncompress base packages
    bsdtar -xf kesl_${_pkgver}-${_pkgverbuild}_amd64.deb
    bsdtar -xf data.tar.xz -C ${pkgdir}/

    # install deb post/pre scripts
    [ ! -d "${pkgdir}/var/opt/kaspersky/kesl/pkgscripts" ] && mkdir -p ${pkgdir}/var/opt/kaspersky/kesl/pkgscripts
    bsdtar -xf control.tar.gz -C ${pkgdir}/var/opt/kaspersky/kesl/pkgscripts
    cp kesl.ini ${pkgdir}/var/opt/kaspersky/kesl/pkgscripts/

    # install licenses
    for lic in $(find ${pkgdir}/var/opt/kaspersky/kesl/install_${pkgver}/opt/kaspersky/kesl/doc/ -maxdepth 1 -mindepth 1 -type f |grep license);do
        install -Dm644 ${lic} "$pkgdir/usr/share/licenses/$pkgname/${lic/*\/}"
    done

    # install startup config
    cp kesl.start.conf ${pkgdir}/var/opt/kaspersky/kesl/pkgscripts/
    sed -i "s/@PKGVER@/$pkgver/g" ${pkgdir}/var/opt/kaspersky/kesl/pkgscripts/kesl.start.conf

    # Arch glue: dpkg placeholder entries + symlink repair, re-checked before each start
    install -Dm755 kesl-arch-helper "${pkgdir}/usr/lib/kesl/kesl-arch-helper"
    install -Dm644 kesl-dpkg-stub.conf "${pkgdir}/usr/lib/systemd/system/kesl.service.d/10-dpkg-stub.conf"
}
