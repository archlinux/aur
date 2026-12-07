# Maintainer: kleintux <reg-archlinux AT klein DOT tuxli DOT ch>
# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Steven Honeyman <stevenhoneyman at gmail com>
# Contributor: Antonio Bonifati
# Contributor: renato 
# Contributor: Spiros Georgaras <sng@hellug.gr>

pkgname=ace-of-penguins
_pkgname=ace
pkgver=1.4
pkgrel=9
pkgdesc="A set of Unix/X solitaire games."
arch=('i686' 'x86_64' 'aarch64')
url="https://www.delorie.com/store/ace/"
license=('GPL-2.0-or-later')
depends=('libx11' 'libxpm' 'libpng' 'zlib')
optdepends=('xorg-fonts-100dpi: help support')

source=("https://www.delorie.com/store/ace/$_pkgname-$pkgver.tar.gz"
        "ace14_fixes.patch"
        "badmatch.patch"
        "imagelib_fix.patch"
        "make-imglib_fix.patch"
        "table_fix.patch"
        "canfield.desktop" 
        "freecell.desktop" 
        "golf.desktop"
        "mastermind.desktop"
        "merlin.desktop"
        "minesweeper.desktop"
        "pegged.desktop"
        "penguins.desktop"
        "solitaire.desktop" 
        "spider.desktop"
        "taipei.desktop"
        "taipei-editor.desktop"
        "thornq.desktop"
)
sha256sums=('1fee3b0533921a42873c0623f33d873a067b1eec58f2c70c01449146e79a4cce'
            '691c6f6f84b4f7ea7779f945623e9136d24bd2fde8130297beb0c861d7c5f31a'
            '32d0eb68be8d018de2377ef38c029e5c83fd560c1ef21b4d716e2029d93dccc0'
            '5b8e37a2defec8bdb14e7e8a68eaf1d02aa7ad5f82c19d3b6e1486f5bf684d95'
            '18e4ef2ec7e73f1ffe9dea5974e86a7f7db028d2ac4968f1aa6026bba3575cf9'
            '5fc1101346744f77702b94c1345b424189567ab93f47bddf9aba2e7e1d96725e'
            'ab554b6d185c3ae5465f1b8d25ed60afc5c3d7fa5cc40ce2cd2f5a5344e99334'
            '2edd25f9d017e61ed6a4cdaa8b7c3b72fe891a5443d510a0ed0163445a5d4802'
            'cc35a81ce06de179ff4ed700e711ac397196c328e45633924e8d6832d08bd3ef'
            '5ae36e92cad7cbcd3eac102b60a910505c429c5a6746c81e7cf9713b2bbedc13'
            '7449ddaa422ea5f03155ac3ff634b79500ff67a52a7f65deaee45e08d892340a'
            '516b776b31f7535c0e09cbdc7287d79ca988cdbb096077897f8895e2a59efecd'
            '915b04de112b35180ef4a24e9b6680b2e8d77e1f8b0cbd43a80abdd72e321fd4'
            'dd9608860d844148ce9d3c029fbcd16de96958df7ff9632a49e0de75e4be7531'
            '79adec926f7093d664ef602f83a821edad94c5c09ab2eaab2644e02eefc344a9'
            'f6679d649da782e7a813875844a0d606333daee9f99228786de7b867bfc24706'
            'f0846688f8e962a7dfbd03e000121adfa2b5288e729c295d2db9ce06e0697e4c'
            'a0ad57362550b0df9b2e4d5d876f7e754eeaa4dd0301e0e206147937eaa7112c'
            '59aef32c16f062d942e154b541fd8f4b067c026d40d59f8ccc80df5d7314953d')
 
build() {
    cd "${srcdir}/${_pkgname}-${pkgver}"
    
    for p in \
        ace14_fixes.patch \
        badmatch.patch \
        imagelib_fix.patch \
        make-imglib_fix.patch \
        table_fix.patch
    do
        patch -p1 -F0 -i "${srcdir}/${p}"
    done
    
    LDFLAGS="$LDFLAGS -lpng -lz -lm" ./configure --prefix=/usr
    make
}

package() {
    cd "${srcdir}/${_pkgname}-${pkgver}"
    make DESTDIR="$pkgdir/" install-strip
    for G in "${srcdir}"/*.desktop; do 
        install -Dm644 $G "${pkgdir}"/usr/share/applications/$(basename $G)
    done
}

