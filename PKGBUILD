# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of emobie:
# the same files and dependencies, without compiling anything.

pkgname=emobie-bin
pkgver=0.11.13
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/emobie'
pkgdesc='Compact emoji palette with macros and optional text expansion (prebuilt)'
license=('MIT')
depends=('webkit2gtk-4.1' 'libayatana-appindicator' 'gtk3' 'libxkbcommon')
optdepends=('wl-clipboard: externally-verified Wayland clipboard for reliable Expand paste; copying emoji from uQ'\''s look=see>do_' 'uq: emoji search in uQ'\''s look=see>do_ (type :) and following uQ'\''s theme' 'acl: setfacl for instant keyboard access after Grant without logout' 'noto-fonts: characters for every font style (script, fraktur, circled and the rest)')
provides=("emobie=$pkgver")
conflicts=('emobie' 'uq<0.3.41')
install='emobie-bin.install'
options=('!strip' '!debug')
source=('emobie-0.11.13-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/emobie/releases/download/v0.11.13/emobie-0.11.13-1-x86_64.pkg.tar.zst')
noextract=("${source[@]%%::*}")
sha256sums=('5c9d85dcb746ab4305b13f322a4edd143de4400b27b60f7002ca6bedf0fac58d')

package() {
    bsdtar -xpf "$srcdir/${source[0]%%::*}" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/emobie" ] || mv "$pkgdir/usr/share/licenses/emobie" "$pkgdir/usr/share/licenses/emobie-bin"
}
