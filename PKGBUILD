# Maintainer: kanya-approve
# Contributor: nekomario28
# Prebuilt Arch Linux package (AUR: melba-bin).
# Uses the published, Ed25519-signed GitHub Release archives for x86_64 and aarch64.

pkgname=melba-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Native Linux Apple Music client — Hi-Res Lossless, bit-perfect ALSA, GUI & TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/nekomario28/melba"
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'BSD-3-Clause' 'ISC' 'Zlib'
         'Unicode-3.0' 'CDLA-Permissive-2.0' 'MIT-0' 'MPL-2.0'
         'OFL-1.1' 'Ubuntu-font-1.0' 'Bitstream-Vera' 'Unlicense' 'CC0-1.0')
depends=('xdg-utils' 'dbus' 'alsa-lib' 'webkit2gtk-4.1' 'gtk3' 'libxkbcommon' 'wayland' 'libglvnd' 'libx11' 'libxcursor' 'libxi' 'libxrandr')
optdepends=('google-chrome: Widevine CDM for AAC subscription streams'
            'sqlite: token capture when signing in with Firefox')
provides=('melba' 'melbad' 'melba-tui')
conflicts=('melba' 'melba-git')
options=('!strip' '!debug')

source_x86_64=("$url/releases/download/v$pkgver/melba-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/melba-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('9f55e65139d2da5ff1903030ff5a15f683243aec20ead176c5eaf8be89e6354e')
sha256sums_aarch64=('2e2f0eb863aab4d74635211e8614201423a09e2569b9ed7e6e6546c4772ac825')

package() {
    local _dir="$srcdir/melba-v$pkgver-$CARCH-unknown-linux-gnu"
    install -Dm755 "$_dir/melba" "$pkgdir/usr/bin/melba"
    install -Dm755 "$_dir/melbad" "$pkgdir/usr/bin/melbad"
    install -Dm755 "$_dir/melba-tui" "$pkgdir/usr/bin/melba-tui"
    install -Dm644 "$_dir/melba.desktop" "$pkgdir/usr/share/applications/melba.desktop"
    install -Dm644 "$_dir/melba.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/melba.svg"

    local _lic="$pkgdir/usr/share/licenses/$pkgname"
    for f in NOTICE.md LICENSE-MIT LICENSE-APACHE SPOTIFAST-LICENSE \
             MELBA-TUI-LICENSE RMPC-LICENSE \
             melba-THIRD-PARTY.txt melbad-THIRD-PARTY.txt melba-tui-THIRD-PARTY.txt \
             receipt.json; do
        install -Dm644 "$_dir/$f" "$_lic/$f"
    done
}
