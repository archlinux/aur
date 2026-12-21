# Maintainer: voxan24 <admin@hessfr.fr>
pkgname=3proxy
pkgver=1.0.6
pkgrel=1
pkgdesc="A tiny crossplatform proxy server"
arch=('any')
url="http://www.3proxy.ru/"
license=('BSD')
depends=('glibc' 'openssl' 'pcre2')
makedepends=('gcc' 'make')
backup=('etc/3proxy/3proxy.cfg')
source=("https://github.com/3proxy/3proxy/archive/$pkgver.tar.gz"
        "3proxy.service"
        "sysusers"
        "tmpfiles"
)
sha256sums=('b2892962eefa35d5496f4a5d14602281b073cab42e821442a37f8a7de98c5edc'
            'eaa4aa2d8792ce3b2873043124532786eebbe59e3e4df864538163b60dbfff3b'
            '862161b0e139a0c501b7c1d1941189234018d9730013f3bb23797a7893a098f5'
            'cf3892e615f10576d9cbb6d324b7f7c35c8364ac12154a7d6cef718638696538')
_prefix=/usr
_etcdir=/etc/3proxy
_initdir=/etc/init.d
_runbase=/run
_logbase=/var/log
# Since 1.0.x Makefile.Linux uses CFLAGS ?= / CC ?= / LN ?=, so flags from
# makepkg.conf are respected without any patching.
build() {
    cd "$srcdir/$pkgname-$pkgver"
    make prefix="$_prefix" DESTDIR="$pkgdir" ETCDIR="$_etcdir" INITDIR=$_initdir BINDIR="/usr/bin" -f Makefile.Linux
}

package() {
    cd "$srcdir/3proxy-$pkgver"
    make prefix="$_prefix" install DESTDIR="$pkgdir" ETCDIR="$pkgdir$_etcdir" INITDIR="$pkgdir$_initdir" RUNBASE="$pkgdir$_runbase" LOGBASE="$pkgdir$_logbase" -f Makefile.Linux
    #mkdir "$pkgdir/usr/lib"
    mv "$pkgdir"/usr/local/3proxy/libexec/*.so "$pkgdir"/usr/lib/
    rm -rf "$pkgdir/usr/local"
    # 1.0.x installs binaries/man pages as 3proxy_*, no renames needed
    rm -f ${pkgdir}${_etcdir}/counters ${pkgdir}${_etcdir}/passwd ${pkgdir}${_etcdir}/bandlimiters "$pkgdir$_etcdir/3proxy.cfg"
    rm -rf "$pkgdir$_etcdir/conf"
    #touch "$pkgdir$_runbase/3proxy/3proxy.pid"
    install -D -m644 copying "${pkgdir}${_prefix}/share/licenses/$pkgname/copying"
    install -D -m644 cfg/3proxy.cfg.sample ${pkgdir}${_etcdir}/3proxy.cfg.sample
    install -D -m644 cfg/counters.sample ${pkgdir}${_etcdir}/counters.sample
    mkdir -p "$pkgdir/usr/lib/systemd/system/"
    install -Dm644 "$srcdir/"sysusers "$pkgdir"/usr/lib/sysusers.d/$pkgname.conf
    install -Dm644 "$srcdir/"tmpfiles "$pkgdir"/usr/lib/tmpfiles.d/$pkgname.conf
    install -D -m644 "$srcdir/3proxy.service" "$pkgdir/usr/lib/systemd/system/"
}

# vim: ts=4 sw=4 et:

