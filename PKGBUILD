# Maintainer: Adam Schadler <ajschadler gmail.com>
# Contributor: Liam Timms <timms5000 gmail.com>
_localname=afni_atlases_dist
pkgname=afni-atlases
pkgver=2.03
pkgrel=1
pkgdesc="Collection of atlases for use in AFNI"
arch=("any")
url="http://afni.nimh.nih.gov"
license=('CC-BY-4.0 AND LicenseRef-AFNI-PublicDomain AND LicenseRef-MNI-McGill')
depends=()
optdepends=("afni")
source=("https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist.tgz"
        "LICENSE::https://afni.nimh.nih.gov/pub/dist/src/README.copyright")
sha256sums=('41b808b5f4e502ebdbfd7b0a0a684abdd0966476b634f7ee48c2289fbf6ac36f'
            '86d6a552038e50f15b618c16322cbb342d6c359cd77f3d9c826c220b7542e8e7')

pkgver() {
    cd "$srcdir/$_localname"
    awk '/^[0-9]+(\.[0-9]+)+([ \t\r]|$)/ { sub(/\r$/, "", $1); print $1; found=1; exit }
         END { exit !found }' AFNI_atlases_version.txt
}

package() {
    # clean up
    rm "$srcdir/$_localname"/AFNI_atlas*.{txt,niml}
    # Install files
    install -D "$srcdir/$_localname"/* -t "$pkgdir"/opt/afni
    install -D "$srcdir/LICENSE" -t "$pkgdir"/usr/share/licenses/$pkgname/
}
