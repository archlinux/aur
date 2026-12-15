pkgname=vsmc2
pkgver=0.6
patchver=.1
pkgrel=1
pkgdesc="Vintage Story Model Creator 2 (VSMC2) for Linux"
arch=('x86_64')
license=('custom')
url="https://github.com/anegostudios/vsmc2/releases/download/"
options=(!debug)

source=(${url}"v${pkgver}.0-alpha/VSMC2.Linux.${pkgver}${patchver}.tar.xz")

sha256sums=('cb4f2ef1e626a4402108ae54a7f1b3993c806c5e6c4e12688ebd087332aa0894')

package() {
    install -dm755 "$pkgdir/opt/$pkgname"
    cp -a "$srcdir/." "$pkgdir/opt/$pkgname/"

    chmod +x "$pkgdir/opt/$pkgname/VSMC2.x86_64"

    install -dm755 "$pkgdir/usr/bin"
    cat > "$pkgdir/usr/bin/vsmc2" <<'EOF'
#!/bin/sh
exec /opt/vsmc2/VSMC2.x86_64 "$@"
EOF
    chmod +x "$pkgdir/usr/bin/vsmc2"
}
