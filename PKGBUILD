# Check deps.json
_rstd_commit=88b47cf2c44f6c67943ebb4d8074383d40060652
_luato_commit=54e82be9a191dda866eeb6809b5081ca3af67c89
_licrypto_commit=fbbb8017aa3d780bd614e2d334f8d1c952681123
_ligraph_commit=26cfca9b2306f1de389487cabfe37f16363ee24f
_liresto_commit=39a1bc0f01762ce702a45a0cfcb92035229a5035

pkgname=lito
pkgver=0.8.17
pkgrel=1
pkgdesc="Module-first C++ build tool with manifest."
arch=(x86_64)
url=https://github.com/litocpp/lito
license=('MIT OR Apache-2.0')
depends=(glibc libgcc lua zstd)
makedepends=(cmake clang lld git ninja llvm libc++)
options=(!lto) # lto+debug crashes clang 23.1.1
source=("git+https://github.com/litocpp/lito.git#tag=v$pkgver"
        "git+https://github.com/litocpp/rstd.git#commit=$_rstd_commit"
        "git+https://github.com/litocpp/luato.git#commit=$_luato_commit"
        "git+https://github.com/litocpp/licrypto.git#commit=$_licrypto_commit"
        "git+https://github.com/litocpp/ligraph.git#commit=$_ligraph_commit"
        "git+https://github.com/litocpp/liresto.git#commit=$_liresto_commit")
sha256sums=('ada444883f03e4443f0ba57713d2e158ba5fd867f2c5b37c8160c259b4237c9e'
            'b5003cf9cf3e61965a9f22be7b30f1f0f41983ccad282af2ca71ce4af0684ed1'
            '5fb52d1018d8817b50efc42a3048eca51a09d9e8a16f5d3f88d01b8c680d7668'
            'ed8b7c6bff467e1643d44a4aea242cb21b588217024c6f5f605951c9e1b1a1ee'
            '90dd0eb2a90813149c0392cbb05ea74d6a23e2a0a76617713088a0bc2bd9f27b'
            'd35de0b3bcd803014dacc4d786e3a2a4e2bc42e965a32c6f46587d4a45361f7c')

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
        -DLITO_USE_SYSTEM_ZSTD=ON
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
