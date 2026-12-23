# Maintainer: blazebsc <blakeisfruity@proton.me>
# Maintainer: ofatrii <pub@oftr.me>
pkgname=froststrap-bin
_tag='v2.0.12'
pkgver=${_tag#v}
pkgver=${pkgver//-/.}
pkgrel=1
pkgdesc="A fork of Fishstrap/Bloxstrap, focused on performance and customization"
arch=('x86_64')
url="https://github.com/Froststrap/Froststrap"
license=('MPL-2.0' 'OFL-1.1')
options=('!strip')
depends=('fontconfig' 'hicolor-icon-theme' 'gcc-libs' 'dbus' 'icu')
source=("https://github.com/Froststrap/Froststrap/releases/download/${_tag}/froststrap-linux-${CARCH}-archlinux.pkg.tar.zst"
    "LICENSE::https://raw.githubusercontent.com/Froststrap/Froststrap/refs/tags/${_tag}/LICENSE"
    "LICENSE-OFL::https://raw.githubusercontent.com/Froststrap/Froststrap/refs/tags/${_tag}/LICENSES/OFL-1.1.txt"
    "LICENSE-Roblox::https://raw.githubusercontent.com/Froststrap/Froststrap/refs/tags/${_tag}/LICENSES/LicenseRef-Roblox.txt")
sha256sums=('b020dfb3bcb2735515e21c0679a438cc79a8f959c0941e44f69ee0e5b4a83e29'
            '1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5'
            '8eea8287e5876b539670cadb82e99f9a7afddec6f6730811be1daf25d2e9bcfd'
            '7181fdae3a19223e72a9916bdbfad2c1e73d8c3b2a7d6de4c0b427cabf53fec1')

package() {
    # Extract the prebuilt Arch package (layout is already correct:
    # /usr/bin/froststrap, native libs in /usr/lib/froststrap)
    tar -xf froststrap-linux-${CARCH}-archlinux.pkg.tar.zst -C "$pkgdir"

    # Remove pacman metadata (ours replaces it), and rename the entry out
    # of the way of the user-level froststrap.desktop that Froststrap
    # itself writes (NoDisplay=true) on every first launch - same-name
    # shadowing would otherwise hide the launcher entry
    rm -f "$pkgdir"/.PKGINFO "$pkgdir"/.MTREE "$pkgdir"/.INSTALL
    mv "$pkgdir/usr/share/applications/froststrap.desktop" \
       "$pkgdir/usr/share/applications/froststrap-app.desktop"

    # Install licenses
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/MPL-2.0"
    install -Dm644 LICENSE-OFL "$pkgdir/usr/share/licenses/$pkgname/OFL-1.1"
    install -Dm644 LICENSE-Roblox "$pkgdir/usr/share/licenses/$pkgname/LicenseRef-Roblox"
}
