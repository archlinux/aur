# Maintainer: Serena Willis <snw@coherent-logic.com>
# For a new release: change pkgver, run updpkgsums, and, for the AUR, makepkg --printsrcinfo > .SRCINFO

pkgbase=freem
pkgname=('freem' 'freem-motif')
pkgver=0.68.1
pkgrel=1
pkgdesc='MUMPS interpreter and database'
arch=('x86_64')
url='https://freem.coherent-logic.com/'
license=('AGPL-3.0-or-later')
makedepends=('readline' 'openssl' 'openmotif' 'hicolor-icon-theme')
checkdepends=('python')
options=('!lto')
# upstream has a hyphen in the version, which pacman does not allow
_ver=${pkgver/rc/-rc}
source=("https://freem.coherent-logic.com/downloads/freem-$_ver.tar.gz"
        'freem.sysusers')
sha256sums=('34f2ecb874e3ce78cf7f5e54f3977c80c108e5491497d71b45952dd0f77e3039'
            '908709b9ded145d4eef935d54ea782462c2d24db1de54d64e1029b256b337e32')

build() {
    cd "freem-$_ver"
    # FreeM turns this off itself, but the flags of makepkg come later
    CFLAGS="${CFLAGS//-Wp,-D_FORTIFY_SOURCE=?/}"
    ./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
        --enable-dashboard --enable-mwapi-motif --enable-tls
    make
}

check() {
    cd "freem-$_ver"
    make check
}

package_freem() {
    depends=('readline' 'openssl' 'sh')
    optdepends=('freem-motif: the fmdash dashboard, and M programs with windows (MWAPI)'
                'curl: get M packages with fmadm install package')
    install=freem.install

    cd "freem-$_ver"
    make DESTDIR="$pkgdir" install
    rm -f "$pkgdir/usr/share/info/dir" "$pkgdir"/usr/lib/freem/*.la
    install -Dm644 scripts/systemd/fedora/freem.service "$pkgdir/usr/lib/systemd/system/freem.service"
    install -Dm644 "$srcdir/freem.sysusers" "$pkgdir/usr/lib/sysusers.d/freem.conf"

    # the files of freem-motif
    local _file
    rm -rf "$srcdir/motif"
    for _file in usr/bin/fmdash usr/lib/freem/mwapi_motif.so usr/share/applications usr/share/icons \
        usr/share/man/man1/fmdash.1
    do
        mkdir -p "$srcdir/motif/${_file%/*}"
        mv "$pkgdir/$_file" "$srcdir/motif/$_file"
    done
}

package_freem-motif() {
    pkgdesc='OSF/Motif programs and windows for FreeM'
    depends=("freem=$pkgver-$pkgrel" 'openmotif' 'hicolor-icon-theme')
    install=freem-motif.install

    cp -a "$srcdir/motif/." "$pkgdir/"
}
