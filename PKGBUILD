# Maintainer: Serena Willis <snw@coherent-logic.com>
# For a new release: change pkgver, run updpkgsums, and, for the AUR, makepkg --printsrcinfo > .SRCINFO

pkgbase=freem
pkgname=('freem' 'freem-motif')
pkgver=0.65.1rc7
pkgrel=1
pkgdesc='MUMPS interpreter and database'
arch=('x86_64')
url='https://freem.coherent-logic.com/'
license=('AGPL-3.0-or-later')
makedepends=('readline' 'openmotif' 'hicolor-icon-theme')
checkdepends=('python')
options=('!lto')
# upstream has a hyphen in the version, which pacman does not allow
_ver=${pkgver/rc/-rc}
source=("https://freem.coherent-logic.com/downloads/freem-$_ver.tar.gz"
        'freem.sysusers')
sha256sums=('7d670dd20c08435f15eb5370d90c74127770e673ce822a25d6523cf97acad91d'
            '908709b9ded145d4eef935d54ea782462c2d24db1de54d64e1029b256b337e32')

build() {
    cd "freem-$_ver"
    # FreeM turns this off itself, but the flags of makepkg come later
    CFLAGS="${CFLAGS//-Wp,-D_FORTIFY_SOURCE=?/}"
    ./configure --prefix=/usr --sysconfdir=/etc --localstatedir=/var \
        --enable-dashboard --enable-mwapi-motif
    make
}

check() {
    cd "freem-$_ver"
    make check
}

package_freem() {
    depends=('readline' 'sh')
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
    for _file in usr/bin/fmdash usr/lib/freem usr/share/applications usr/share/icons \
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
