pkgname=kraken2
pkgver=2.18.0rc2
_pkgver=${pkgver/rc/-RC}
pkgrel=2
pkgdesc="Improved version of kraken ultrafast metagenomic sequence classification tool. https://doi.org/10.1186/s13059-019-1891-0"
arch=('x86_64')
url="https://github.com/DerrickWood/kraken2"
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libgomp' 'blast+' 'perl' 'bash' 'python')
makedepends=('zlib')
optdepends=('wget: download databases via FTP/HTTP (kraken2-build)'
            'rsync: download NCBI taxonomy and libraries (kraken2-build)'
            'gzip: read gzip-compressed inputs'
            'bzip2: read bzip2-compressed inputs'
            'procps-ng: daemon mode process checks (k2 --use-daemon)')
source=("${pkgname}-${_pkgver}.tar.gz::https://github.com/DerrickWood/kraken2/archive/refs/tags/v${_pkgver}.tar.gz"
        'Makefile.patch'
        )
sha256sums=('d47f84cf9ad0f5a4814c11fda510da375a7e7c4bfca69cbd34c63054c7a86b98'
            '2db984d2b911768cf0da792fff0d0078dcee885c3d2310250638da30b12379dd')

prepare() {
    cd ${pkgname}-${_pkgver}
    # patch makefile to use $(DESTDIR) and LDFLAGS
    patch -p1 < ${srcdir}/Makefile.patch
}

build() {
    cd ${pkgname}-${_pkgver}/src
    export KRAKEN2_DIR=/usr/lib/kraken2
    make

}

check() {
    cd "${pkgname}-${_pkgver}"
    local _test_inst="${srcdir}/_test_inst"
    local _test_work="${srcdir}/_test_work"
    rm -rf "${_test_inst}" "${_test_work}"
    ./install_kraken2.sh "${_test_inst}"
    tests/e2e.sh "${_test_inst}" "${_test_work}"
    rm -rf "${_test_inst}" "${_test_work}"
}

package() {
  cd ${pkgname}-${_pkgver}/src
    install -d ${pkgdir}/usr/bin
    install -d ${pkgdir}/usr/lib/kraken2
    install -d ${pkgdir}/usr/share/${pkgname}
    make DESTDIR="${pkgdir}"/ install
    cd ..
    # copy kraken2 scripts to appropriate location using modified commands from 'install_kraken2.sh'
    export KRAKEN2_DIR=${pkgdir}/usr/lib/kraken2
    for file in scripts/*
     do
        perl -pl -e 'BEGIN { while (@ARGV) { $_ = shift; ($k,$v) = split /=/, $_, 2; $H{$k} = $v } }'\
           -e 's/#####=(\w+)=#####/$H{$1}/g' \
           "KRAKEN2_DIR=/usr/lib/kraken2" "VERSION=${_pkgver}" \
           < "$file" > "$KRAKEN2_DIR/$(basename $file)"
    if [ -x "$file" ]
     then
        chmod +x "$KRAKEN2_DIR/$(basename $file)"
    fi
    done
    for bin in k2 kraken2 kraken2-build kraken2-inspect; do
        ln -s "/usr/lib/${pkgname}/${bin}" "${pkgdir}/usr/bin/${bin}"
    done
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    cp -r --no-preserve=ownership data/ "${pkgdir}/usr/share/${pkgname}/"

}

