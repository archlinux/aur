# Maintainer: bipin Kumar <kbipinkumar@pm.me>

pkgname=hifiasm
pkgver=0.25.0
pkgrel=3
pkgdesc="Haplotype-resolved de novo assembler for PacBio Hifi reads. https://doi.org/10.1038/s41592-020-01056-5"
arch=(x86_64)
url="https://github.com/chhylp123/hifiasm"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'zlib')
source=(
    "$pkgname-$pkgver.tar.gz::"https://github.com/chhylp123/hifiasm/archive/refs/tags/${pkgver}.tar.gz""
    "LDFLAG.patch::"https://patch-diff.githubusercontent.com/raw/chhylp123/hifiasm/pull/484.patch""
)
b2sums=('33648938af1d84f0591fa4b310b935c5dfb9a84543dbd82705b750c2c50b7c18830d1d2f970bf2d342e5ad9783c72ea69b728af2a2f60f59176c2585fa73c427'
        '9f62d8da012095aef883c1a831226f4e43ca0d1eaba4429c864ff3dd006c5c692bcacdf3e7e1c71e66d2df59dbb4bc8730fc9629f5cf57afa9e9f8a0ccbd13fe')

prepare() {
    cd ${pkgname}-${pkgver}
    patch -p1 <${srcdir}/LDFLAG.patch
    sed -i '1i #include <linux/types.h>' Assembly.cpp

}

build() {
    cd ${pkgname}-${pkgver}
    export LDFLAGS="-Wl,-z,relro,-z,now"
    make
}

package() {
    cd ${pkgname}-${pkgver}
    install -Dm755 hifiasm "$pkgdir"/usr/bin/hifiasm
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    mkdir -p ${pkgdir}/usr/share/man/man1/
    cp hifiasm.1 ${pkgdir}/usr/share/man/man1/hifiasm.1
}
