# Maintainer: ELECTRO
pkgname=tempest-selinux-utils
pkgver=0.0.1
pkgrel=1
pkgdesc='TEMPEST SELinux boolean, login and runtime labeling utilities'
url='https://github.com/ItzELECTR0/tempest-selinux'
arch=(x86_64)
license=('GPL-2.0-only')
depends=(libselinux libsemanage json-c policycoreutils selinux-python systemd procps-ng glibc)
optdepends=("sudo: terminal elevation" "opendoas: preferred terminal elevation" 'tempest-selinux-policy: runtime labels and TEMPEST login profiles')
makedepends=('zig>=0.16')
checkdepends=(desktop-file-utils)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.xz")
sha256sums=('4169873a8fc91146124fd3acb4c8d81396afc810195dbe1c30c967f4d602ce34')
prepare() {
    cp "$srcdir/$pkgname-$pkgver/build.zig" .
    cp "$srcdir/$pkgname-$pkgver/tempest-watch.desktop" .
    cp "$srcdir/$pkgname-$pkgver/tempest-profile-rollback.timer" .
    cp "$srcdir/$pkgname-$pkgver/tempest-profile-rollback.service" .
    cp "$srcdir/$pkgname-$pkgver/sources.sha256" .
    (cd "$srcdir/$pkgname-$pkgver" && sha256sum --strict -c "$srcdir/sources.sha256")
    mkdir -p cli
    cp "$srcdir/$pkgname-$pkgver"/cli/{main.zig,labels.zig,booleans.zig,settings.c,read-booleans.c,linux.c,profile.zig,profile.c} cli/
}

build() {
    zig build -Doptimize=ReleaseSafe --prefix "$srcdir/out"
}

check() {
    zig build test
    desktop-file-validate tempest-watch.desktop
    "$srcdir/out/bin/setempest" --help
}

package() {
    install -Dm644 -t "$pkgdir/usr/lib/systemd/system/" tempest-profile-rollback.{service,timer}
    install -Dm755 "$srcdir/out/bin/setempest" "$pkgdir/usr/bin/setempest"
    install -Dm755 "$srcdir/out/bin/read-booleans" "$pkgdir/usr/lib/tempest/read-booleans"
    install -Dm644 tempest-watch.desktop "$pkgdir/etc/xdg/autostart/tempest-watch.desktop"
}
