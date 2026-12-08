# Maintainer: blazebsc <blakeisfruity@proton.me>
# Maintainer: ofatrii <pub@oftr.me>
pkgname=froststrap-bin
_tag='v2.0.8'
pkgver=${_tag#v}
pkgver=${pkgver//-/.}
pkgrel=4
pkgdesc="A fork of Fishstrap/Bloxstrap, focused on performance and customization"
arch=('x86_64')
url="https://github.com/Froststrap/Froststrap"
license=('MPL-2.0')
options=('!strip')
depends=('fontconfig' 'hicolor-icon-theme' 'gcc-libs' 'dbus' 'icu')
source=("https://github.com/Froststrap/Froststrap/releases/download/${_tag}/Froststrap-linux-x64-archlinux.pkg.tar.zst"
    "LICENSE::https://raw.githubusercontent.com/Froststrap/Froststrap/refs/tags/${_tag}/LICENSE")
sha256sums=('15404bbcdf98a7b1a9ea0669f19493fb5b0af25b4c752f47c9ae50eb7ee75952'
            '1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5')

package() {
    # Extract the prebuilt Arch package (layout is already correct:
    # /usr/bin/froststrap, native libs in /usr/lib/froststrap)
    tar -xf Froststrap-linux-x64-archlinux.pkg.tar.zst -C "$pkgdir"

    # Remove pacman metadata (ours replaces it), the AppImage marker that
    # makes launchers mislabel the entry, and rename the entry out of the
    # way of the user-level froststrap.desktop that Froststrap itself
    # writes (NoDisplay=true) on every first launch - same-name shadowing
    # would otherwise hide the launcher entry
    rm -f "$pkgdir"/.PKGINFO "$pkgdir"/.MTREE "$pkgdir"/.INSTALL
    sed -i '/^X-AppImage-Version=/d' "$pkgdir/usr/share/applications/froststrap.desktop"
    mv "$pkgdir/usr/share/applications/froststrap.desktop" \
       "$pkgdir/usr/share/applications/froststrap-app.desktop"

    # Install licenses
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/MPL-2.0"
}
