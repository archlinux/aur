# Maintainer: Gazon2051 <gazon2051@gmail.com>
pkgname=jacartauc-bin
_pkgname=jacartauc
pkgver=3.3.6
_build=3921
pkgrel=1
_domain="aladdin-rd.ru"
_dir="upload/downloads/JaCarta_UC/jacarta-$pkgver/lunix/distributions"
pkgdesc="JaCarta Unified Client and PKCS#11 library by Aladdin R.D. (binary release)"
arch=('x86_64')
url="https://aladdin-rd.ru"
license=('LicenseRef-AladdinRD')
depends=(
    'pcsclite'
    'ccid'
    'gtk3'
    'libxcb'
    'xcb-util-wm'
    'xcb-util-image'
    'xcb-util-keysyms'
    'xcb-util-renderutil'
    'libxkbcommon-x11'
    'pcre2'
    'polkit'
)
makedepends=('libarchive' 'gzip')
provides=('jacartauc')
conflicts=('jacartauc')
options=('!strip' '!debug')
install="${pkgname}.install"
source=(
    "https://${_domain}/${_dir}/${_pkgname}_${pkgver}.${_build}_rpm_x64.tgz"
    "${pkgname}-ccid.hook"
)
sha256sums=('d62d97880b48c5f56afcd269d87d8917e672b76c434112d759ab5fb6087e8cc4'
            'b17d140503f3eddb6ee13753c1f8d88f96e89d6046dafea2cf20d9bc05245734')

prepare() {
    mkdir -p "${srcdir}/extracted"
    for rpm_file in "${srcdir}"/*.rpm; do
        bsdtar -xf "${rpm_file}" -C "${srcdir}/extracted"
    done

    gunzip -f "${srcdir}/extracted/opt/jacartauc/bin/JaCartaUC.gz"

    rm -f "${srcdir}/extracted/opt/jacartauc/bin/platforms/libqwayland-generic.so"

    sed -i '/\.backup/d' "${srcdir}/extracted/tmp/PLIST/Linux/update_all_plists.sh"
}

package() {
    cd "${srcdir}/extracted"

    install -d "${pkgdir}/opt/jacartauc"
    cp -a opt/jacartauc/* "${pkgdir}/opt/jacartauc/"
    chmod 755 "${pkgdir}/opt/jacartauc/bin/JaCartaUC" "${pkgdir}/opt/jacartauc/bin/jacartauc.sh"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/jacartauc/bin/jacartauc.sh "${pkgdir}/usr/bin/jacartauc"

    install -d "${pkgdir}/usr/lib"
    cp -a usr/lib64/*.so* "${pkgdir}/usr/lib/"
    cp -a usr/lib64/i18nJcAuth "${pkgdir}/usr/lib/"
    install -Dm644 usr/lib64/jckt2.txt "${pkgdir}/usr/lib/jckt2.txt"
    install -Dm644 usr/lib64/jcverify.txt "${pkgdir}/usr/lib/jcverify.txt"

    local _pkcs_lib
    _pkcs_lib=$(basename usr/lib64/libjcPKCS11-2.so.*)
    ln -s "${_pkcs_lib}" "${pkgdir}/usr/lib/libjcPKCS11-2.so.1"
    ln -s "${_pkcs_lib}" "${pkgdir}/usr/lib/libjcPKCS11-2.so"

    install -Dm755 usr/lib64/jcverify "${pkgdir}/usr/bin/jcverify"
    ln -s /usr/bin/jcverify "${pkgdir}/usr/lib/jcverify"

    install -d "${pkgdir}/usr/share/p11-kit/modules"
    cat << 'EOF' > "${pkgdir}/usr/share/p11-kit/modules/jacarta.module"
module: /usr/lib/libjcPKCS11-2.so
EOF

    install -Dm644 usr/share/applications/jacartauc.desktop "${pkgdir}/usr/share/applications/jacartauc.desktop"
    sed -i 's|^Exec=.*|Exec=/usr/bin/jacartauc|' "${pkgdir}/usr/share/applications/jacartauc.desktop"
    sed -i 's|^Icon=.*|Icon=jacartauc|' "${pkgdir}/usr/share/applications/jacartauc.desktop"

    for size in 16 24 32 48 256 512; do
        install -Dm644 "opt/jacartauc/bin/jacartauc-${size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/jacartauc.png"
    done

    install -Dm644 etc/polkit-1/rules.d/00-aladdin-pcsc.rules \
        "${pkgdir}/usr/share/polkit-1/rules.d/00-aladdin-pcsc.rules"

    install -d "${pkgdir}/usr/share/jacartauc/plist"
    install -m755 tmp/PLIST/Linux/*.sh "${pkgdir}/usr/share/jacartauc/plist/"
    install -m644 tmp/PLIST/Linux/NoDeviceInfo.plist "${pkgdir}/usr/share/jacartauc/plist/"

    install -Dm644 "${srcdir}/${pkgname}-ccid.hook" \
        "${pkgdir}/usr/share/libalpm/hooks/${pkgname}-ccid.hook"

    install -dm1777 "${pkgdir}/var/log/jacartauc"

    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    cat << 'EOF' > "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
Proprietary software by Aladdin R.D. (АО "Аладдин Р.Д.").
Terms of use: https://aladdin-rd.ru
EOF
}

