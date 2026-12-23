# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of emobie:
# the same files and dependencies, without compiling anything.

pkgname=emobie-bin
pkgver=0.11.11
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/emobie'
pkgdesc='Compact emoji palette with macros and optional text expansion (prebuilt)'
license=('MIT')
depends=('webkit2gtk-4.1' 'libayatana-appindicator' 'gtk3' 'libxkbcommon')
optdepends=('wl-clipboard: externally-verified Wayland clipboard for reliable Expand paste; copying emoji from uQ'\''s look=see>do_' 'uq: emoji search in uQ'\''s look=see>do_ (type :) and following uQ'\''s theme' 'acl: setfacl for instant keyboard access after Grant without logout' 'noto-fonts: characters for every font style (script, fraktur, circled and the rest)')
provides=('emobie=0.11.11')
conflicts=('emobie' 'uq<0.3.41')
install='emobie-bin.install'
options=('!strip' '!debug')
source=('emobie-0.11.11-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/emobie/releases/download/v0.11.11/emobie-0.11.11-1-x86_64.pkg.tar.zst')
noextract=('emobie-0.11.11-1-x86_64.pkg.tar.zst')
sha256sums=('28063694802ac81514e6235874fea894cf0ab893c13078bbe06616648ff06431')

package() {
    bsdtar -xpf "$srcdir/emobie-0.11.11-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/emobie" ] || mv "$pkgdir/usr/share/licenses/emobie" "$pkgdir/usr/share/licenses/emobie-bin"
}
