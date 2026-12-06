# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: spyware pegasus forensics mobile-security ioc

pkgname=zero-breach-toolkit-bin
_pkgname=zero-breach-toolkit
pkgver=3.0.4
pkgrel=1
pkgdesc='Offline checks for known mercenary spyware and other signs of compromise (upstream program build)'
arch=('x86_64')
url='https://github.com/interplains/Zero-Breach-Toolkit'
license=('Apache-2.0')
depends=('glibc' 'zlib')
optdepends=('android-tools: adb access for Android acquisition')
provides=("$_pkgname")
conflicts=("$_pkgname")
# PyInstaller one-file program: stripping corrupts its embedded archive.
options=('!strip' '!debug')
_rel="$url/releases/download/v$pkgver"
source=("$_pkgname-$pkgver-linux-x64.tar.gz::$_rel/$_pkgname-linux-x64.tar.gz"
        "SHA256SUMS-programs-$pkgver.txt::$_rel/SHA256SUMS-programs.txt"
        "SHA256SUMS-programs-$pkgver.txt.asc::$_rel/SHA256SUMS-programs.txt.asc")
sha256sums=('0a31d08f1f60a026932222d81fd765c78bcbbc39b7263a04f4576d63a3b06ba6'
            'f8f2efece8bc878d83193a5b0740cf699a0706c0971a69cc3e27357e172e9d3e'
            'SKIP')
# Archive Genocide <archive@archivegenocide.com>; key also in keys/pgp/
validpgpkeys=('C24EC92B12D6670A2516065F9B4D575499AFA53C')

prepare() {
    # makepkg has checked the signature on SHA256SUMS-programs; the tarball must match it.
    local _sum
    _sum=$(awk -v f="$_pkgname-linux-x64.tar.gz" '$2 == f { print $1 }' "SHA256SUMS-programs-$pkgver.txt")
    if [[ -z $_sum ]] || ! echo "$_sum  $_pkgname-$pkgver-linux-x64.tar.gz" | sha256sum -c --quiet -; then
        error 'tarball does not match the signed SHA256SUMS-programs.txt'
        return 1
    fi
}

package() {
    install -Dm755 "$_pkgname-linux-x64/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
}
