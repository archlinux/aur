# Maintainer: KafCoppelia <k740677208@gmail.com>
# SPDX-License-Identifier: 0BSD

pkgname=uniscrcpy-bin
pkgver=1.0.3
pkgrel=1
pkgdesc='Screen mirroring and remote control for Android, iOS, and HarmonyOS NEXT'
arch=('x86_64')
url='https://github.com/taxiao213/uniscrcpy'
license=('Apache-2.0')
depends=('alsa-lib' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libatomic' 'libstdc++' 'libx11'
    'libxext' 'libxi' 'libxrender' 'libxtst' 'libxxf86vm')
optdepends=(
    'usbmuxd: USB discovery and control for iOS devices'
    'android-udev: udev rules for Android USB devices without root'
)
provides=("uniscrcpy=$pkgver")
conflicts=('uniscrcpy')
options=('!strip' '!debug')
source=(
    "$url/releases/download/v$pkgver/uniscrcpy-v$pkgver-linux-x64.tar.gz"
    'uniscrcpy.desktop'
)
sha256sums=(
    '80aaef23b4a10a8b7b231b2ac9cc710ece13dc037f158e4b87f97290aeadcce4'
    '18b9593e043afafc8963abb6422dfa05435b7d906a55bbcdee8db1f1746a5805'
)

package() {
    local _src="$srcdir/uniscrcpy-v$pkgver-linux-x64"

    install -dm755 "$pkgdir/usr/lib/uniscrcpy" "$pkgdir/usr/bin"
    cp -dr --preserve=mode,timestamps "$_src/uniscrcpy/." "$pkgdir/usr/lib/uniscrcpy/"
    ln -s /usr/lib/uniscrcpy/bin/uniscrcpy "$pkgdir/usr/bin/uniscrcpy"

    install -Dm644 "$srcdir/uniscrcpy.desktop" \
        "$pkgdir/usr/share/applications/uniscrcpy.desktop"
    install -Dm644 "$_src/uniscrcpy/lib/uniscrcpy.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/uniscrcpy.png"

    install -Dm644 "$_src/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$_src/THIRD-PARTY-NOTICES.md" \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
    install -Dm644 "$_src/uniscrcpy/lib/runtime/legal/java.base/ASSEMBLY_EXCEPTION" \
        "$pkgdir/usr/share/licenses/$pkgname/ASSEMBLY_EXCEPTION"
    install -Dm644 "$_src/README.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$_src/README.en.md" \
        "$pkgdir/usr/share/doc/$pkgname/README.en.md"
}
