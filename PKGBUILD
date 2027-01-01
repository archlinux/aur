# Maintainer: willow <willow@purring.fyi>

_kits=('LITLWALK' 'JUUNEN' 'TEAROUT' # 2027-01-01
       )

pkgname=ferrojack-kei-7packs
pkgver=20270101
pkgrel=1
pkgdesc='Additional sample KITs for kei every week of 2027'
arch=('any')
url='https://ferrojack.com/kits.php'
license=('LicenseRef-custom')
source=($( for _kit in "${_kits[@]}"; do
               echo "https://ferrojack.com/files/7P_$_kit.zip"
           done; ))
b2sums=('336927d7d688effe4e9dbde666cbe9fe4abc08c425ecc775272a6d60bb1acca2c7074e576dfa05eafc629f6af7274835c5aad5841d8c50621f007c81c5ebd1ff'
        '0c1894c4764bc94b0d264c0ab2e6d290f5c779147a01459927e4d6b61ba77659efd5be8f554fccea1e70e53df1dd6dfe450949fe179c9e385f6770b919dfd26c'
        'b4b4d700c07bccf52cba3aa1f5bc1f4770cd533124c75a22d3b007171521a00bd8f7ecaa91085b3b28140639589c70cc511979226bab48f52af6ee5b82b8f404')

package() {
    mkdir -p "$pkgdir/usr/share/kei"
    cp -r KITS SEQS "$pkgdir/usr/share/kei"
}
