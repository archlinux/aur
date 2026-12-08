# Maintainer:  Iyán Méndez Veiga <me (at) iyanmv (dot) com>
# Contributor: Daniel Bermond <dbermond@archlinux.org>
# Contributor: Det <nimetonmaili g-mail> 

# check the latest version with:
# $ curl -sL https://dl.google.com/linux/earth/deb/dists/stable/main/binary-amd64/Packages | grep -Pom1 'Version: \K[^-]*'

pkgname=google-earth-pro
pkgver=7.3.7.1463
pkgrel=1
pkgdesc="3D interface to explore the globe, terrain, streets, buildings and other planets (Pro version)"
arch=(x86_64)
url="https://www.google.com/earth/"
license=(LicenseRef-Google-custom)
depends=(
    alsa-lib
    desktop-file-utils
    fontconfig
    glu
    gst-plugins-base-libs
    hicolor-icon-theme
    libcups
    libsm
    libproxy
    libxi
    libxml2-legacy
    libxrender
    sqlite
)
provides=(google-earth)
options=('!strip' '!emptydirs')
install="${pkgname}.install"
source=(
    "https://dl.google.com/linux/earth/deb/pool/main/g/google-earth-pro-stable/google-earth-pro-stable_${pkgver}-r0_amd64.deb"
    'Google-Terms-of-Service.html'::'https://www.google.com/intl/ALL/policies/terms/index.html'
    'Google-Earth-Additional-Terms-of-Service.html'::'https://www.google.com/help/terms_maps.html'
    'Legal-Notices-for-Google-Earth-and-Google-Earth-APIs.html'::'https://www.google.com/help/legalnotices_maps.html'
    'Google-Privacy-Policy.html'::'https://www.google.com/intl/ALL/policies/privacy/index.html'
)
noextract=("google-earth-pro-stable_${pkgver}-r0_amd64.deb")
b2sums=('0564c3a75e1afd33b14131411a7d705b6b668e2335801f5e0e55dc5671b0d6e451eeafe8f6a453b75b7f4c7722b51aa3215680fddf8aecb0c8b0640626a98235'
        'e7e0f9f4d9cabd896991c6e292cac064ff0cc4132619c8d8840a0b54999ceb7f93f3f88f8a55f4993692f84738d699def2a3ea73353bde2ebd7409f02d66af13'
        'bc43a0dacb11749a9df3352b4a390a575c3e5ee700eb080c03267d2583019e9287ea14cb8d9bb8100d781de4376b9e5cf552526e2081eb769ffc6b4f322fa0d0'
        'ecb958bf00a2f831035c43acd7e356fc0117f8a51f4a661de742cf52d37a27f9aa6ad7aca9b0e8c3fbabba9e66465ae0d819a4e2979e0ea46d648dd576418082'
        '9e58f9f587089b2801b7ccf3197d0f1dc9aaf3a07e8600c4198910ef882acbaa1cee246ecfcc5aa2110c9da9bf1119374202b18d7e032cd6705335285f924dfc')

_installdir='/opt/google/earth/pro'

prepare() {
    mkdir -p "${pkgname}-${pkgver}"
    bsdtar -xf "google-earth-pro-stable_${pkgver}-r0_amd64.deb" -C "${pkgname}-${pkgver}"
}

package() {
    bsdtar -xf "${pkgname}-${pkgver}/data.tar.xz" -C "$pkgdir"
    
    # desktop file
    mv "${pkgdir}/${_installdir}/google-earth-pro.desktop" "${pkgdir}/usr/share/applications"
    
    # icons
    local _res
    for _res in 16 22 24 32 48 64 128 256
    do
        install -D -m644 "${pkgdir}/${_installdir}/product_logo_${_res}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_res}x${_res}/apps/google-earth-pro.png"
    done
    
    # remove the debian-intended cron job and duplicated images
    rm -r "${pkgdir}/etc/cron.daily" "${pkgdir}/${_installdir}"/product_logo_*.png
    
    # fix search
    sed -i '/googleearth-bin/s/^/LC_NUMERIC=en_US.UTF-8 /' "${pkgdir}/${_installdir}/googleearth"

    # licenses
    local _file
    for _file in 'Google-Terms-of-Service.html' \
                 'Google-Earth-Additional-Terms-of-Service.html' \
                 'Legal-Notices-for-Google-Earth-and-Google-Earth-APIs.html' \
                 'Google-Privacy-Policy.html'
    do
        install -D -m644 "$_file" "${pkgdir}/usr/share/licenses/${pkgname}/${_file}"
    done

    # Remove SGID
    chmod -R 'a-s' "${pkgdir}"

    # Remove vendored libraries
    rm "$pkgdir"/$_installdir/libxml2.so.2
}
