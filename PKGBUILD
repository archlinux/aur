# Check deps.json
_rstd_commit=e574b45e74d77fbf53d70d08374244b313c2bece
_luato_commit=ff2f2cd4a39848b730e9dce6916f0dbbf632784b
_licrypto_commit=dc7c686a3659b5708abe38b4b682a3108fd887c6
_ligraph_commit=3bc12a230498ddf168db992a91c1b6f1e876ca8d
_liresto_commit=f5edd2cd78f5efccee9ff68b0e89197cc8269d3c
_licompto_commit=4d77e7ba13f2fd305af6330a9df34f688c1d691e

pkgname=lito
pkgver=0.8.24
pkgrel=1
pkgdesc="Module-first C++ build tool with manifest."
arch=(x86_64)
url=https://github.com/litocpp/lito
license=('MIT OR Apache-2.0')
depends=(glibc libgcc lua)
makedepends=(cmake clang lld git ninja llvm libc++)
options=(!lto) # lto+debug crashes clang 23.1.1
source=("git+https://github.com/litocpp/lito.git#tag=v$pkgver"
        "git+https://github.com/litocpp/rstd.git#commit=$_rstd_commit"
        "git+https://github.com/litocpp/luato.git#commit=$_luato_commit"
        "git+https://github.com/litocpp/licrypto.git#commit=$_licrypto_commit"
        "git+https://github.com/litocpp/ligraph.git#commit=$_ligraph_commit"
        "git+https://github.com/litocpp/liresto.git#commit=$_liresto_commit"
        "git+https://github.com/litocpp/licompto.git#commit=$_licompto_commit")
sha256sums=('be7a425910ffe6a7bbc2928df0cc3d84f95b81c7c4b505b4eba3022a90949e06'
            'e58fe3ab51f45bc8ccd269b7f2b7ff2c8a9f453931cb698cbe7379e0c679645c'
            '25e4a48b0100c7ddf50b253d8705b7da850451cfd3e98b31ff48e21e8e78a3e8'
            '335b2d4b359eebb8aaf515004bbaa52d4e4321c5bd0d6727fcebc5ffb7bce85b'
            '5b8e25c3267198404157e2dc326c5c90309fdd3a312d3df6f28815be9dd8cb17'
            'd77216fc7407acfb6d4abf119c575a29d639250fab45e8934f33e707b0226715'
            'f33944bb1a93d89f20184ab84adf8beafdd1302b30065f5bbf14318cb0cd9c19')

build() {
    # ld.lld: error: undefined symbol: open(char const*, int pass_dynamic_object_size1, unsigned int)
    CXXFLAGS="${CXXFLAGS//-Wp,-D_FORTIFY_SOURCE=3/}"

    CXXFLAGS+=" --stdlib=libc++"

    cmake -B build -S "lito" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_C_COMPILER=clang \
        -DCMAKE_CXX_COMPILER=clang++ \
        -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=OFF‎\
        -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
        -DFETCHCONTENT_SOURCE_DIR_RSTD="$srcdir/rstd" \
        -DFETCHCONTENT_SOURCE_DIR_LUATO="$srcdir/luato" \
        -DFETCHCONTENT_SOURCE_DIR_LICRYPTO="$srcdir/licrypto" \
        -DFETCHCONTENT_SOURCE_DIR_LIGRAPH="$srcdir/ligraph" \
        -DFETCHCONTENT_SOURCE_DIR_LIRESTO="$srcdir/liresto" \
        -DFETCHCONTENT_SOURCE_DIR_LICOMPTO="$srcdir/licompto"
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
