# Maintainer: ruslan
# SPDX-License-Identifier: GPL-2.0-or-later

pkgname=plasma-keyboard-full-steamos-bin
pkgver=6.8.80.r575.g34e4155
pkgrel=1
pkgdesc="KDE Plasma virtual keyboard with full desktop layouts, built for SteamOS 3.9.5"
arch=('x86_64')
url="https://github.com/tguruslan/plasma-keyboard-full"
license=('GPL-3.0-only' 'LGPL-2.1-only')
depends=(
    'anthy'
    'kcmutils>=6.28' 'kcmutils<6.29'
    'kconfig>=6.28' 'kconfig<6.29'
    'kcoreaddons>=6.28' 'kcoreaddons<6.29'
    'kcrash>=6.28' 'kcrash<6.29'
    'kemoji-steamos-bin>=0.2.r126.g161aa2a'
    'kguiaddons>=6.28' 'kguiaddons<6.29'
    'ki18n>=6.28' 'ki18n<6.29'
    'kirigami>=6.28' 'kirigami<6.29'
    'kirigami-addons'
    'kitemmodels>=6.28' 'kitemmodels<6.29'
    'kpackage>=6.28' 'kpackage<6.29'
    'libchewing'
    'libhangul'
    'libpinyin'
    'libplasma>=6.7.3' 'libplasma<6.8'
    'libxkbcommon'
    'qt6-base>=6.11.1' 'qt6-base<6.12'
    'qt6-declarative>=6.11.1' 'qt6-declarative<6.12'
    'qt6-multimedia>=6.11.1' 'qt6-multimedia<6.12'
    'qt6-virtualkeyboard>=6.11.1' 'qt6-virtualkeyboard<6.12'
    'qt6-wayland>=6.11.1' 'qt6-wayland<6.12'
    'wayland'
)
provides=('plasma-keyboard')
conflicts=('plasma-keyboard' 'plasma-keyboard-git' 'plasma-keyboard-full' 'plasma-keyboard-full-git')
options=('!strip' '!debug')
_release=v0.1.0-steamos
_archive="plasma-keyboard-full-git-${pkgver}-1-x86_64.pkg.tar.zst"
source=("${url}/releases/download/${_release}/${_archive}")
noextract=("$_archive")
sha256sums=('e1fd0aea5b0c2afc317331fc878e43b4aa893ba8684f6393c8e491fa6ba4643d')

package() {
    bsdtar -xf "$srcdir/$_archive" -C "$pkgdir" usr
}
