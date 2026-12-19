# Maintainer: Benjamin Vialle <archlinux@vialle.io>
# PGP ID: 72DF86FBBBBD5EDAE8FF1834826884A347F9FD9A
# Contributor: puleiya <ninettristan@gmail.com>
pkgname=zedpro
pkgver=2026.3.6
pkgrel=2
pkgdesc="Zed! Encrypted containers manager"
arch=("x86_64")
url="http://www.primx.eu"
license=("Prim'X")
depends=("libxml2-legacy" "libxslt" "qt5-base" "hicolor-icon-theme" "libldap-2.5")
makedepends=("unzip")
conflicts=("zedfree")
options=("!strip" "!emptydirs")
install=${pkgname}.install
source=("ZEDPRO-${pkgver}.Ubuntu24.04.amd64.deb::https://www.zedencrypt.com/file/get/-/item_key/13802-25-fae4f9b1"
        "AdminPack.Ubuntu.2025.1.zip::https://www.zedencrypt.com/file/get/-/item_key/13802-52-28933929")
sha512sums=("55122797fd68755d47e34f12a5b0ed5364b59a8464439f11f78a92e51be5e4586e0b5f508f77e12d5414b43e26230b4f0840501c731c2606260eaa594e4036db"
            "df1db7465fb9d7d5b53f7d65067385eae8246a7f47bb4360ab3c8900743c7548186f84e44fd83f3262e7d5e095d66151479ecd1677ec06899fdaae82598499eb")

build() {
    # Extract package data from the Debian package
    cd ${srcdir}
    ar -x "ZEDPRO-${pkgver}.Ubuntu24.04.amd64.deb"
    unzip -p AdminPack.Ubuntu.2025.1.zip AdminPack.ubuntu.24.04_2025.1.tar.gz | tar -xz
}

package() {
    # Extract package data
    tar -xf "${srcdir}"/data.tar.zst -C "${pkgdir}"
    install -m755 zedcmd ${pkgdir}/usr/bin
    install -m644 "ZEDPRO Configuration Guide EN.pdf" "${pkgdir}/usr/share/doc/zed_pro/en/ZEDPRO Configuration Guide.pdf"
    find "${pkgdir}" -type d -print0 | xargs -0 chmod 755
}
