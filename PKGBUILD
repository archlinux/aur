# Maintainer: Yubo Cao <cao2006721@gmail.com>

pkgname=flectar-mail-bin
_pkgname=flectar-mail
pkgver=0.1.0beta.1
_tagver=$(sed -E 's/^([0-9.]+)([[:alpha:]])/\1-\2/' <<<"$pkgver")
pkgrel=1
pkgdesc='Native email client built with Rust and Slint'
arch=('x86_64')
url='https://github.com/flectar/mail'
license=('AGPL-3.0-only')
depends=('fontconfig' 'fuse3' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libgpg-error'
         'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'wayland'
         'xdg-utils')
optdepends=('org.freedesktop.secrets: storing account credentials'
            'gnupg: OpenPGP signing and encryption'
            'xdg-desktop-portal: native file dialogs')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_raw=https://raw.githubusercontent.com/flectar/mail/v$_tagver
source=("$_pkgname-$pkgver.AppImage::$url/releases/download/v$_tagver/$_pkgname-$_tagver-linux-x64.AppImage"
        "com.flectar.mail-$pkgver.desktop::$_raw/resources/com.flectar.mail.desktop"
        "com.flectar.mail-$pkgver.svg::$_raw/resources/app-icon/flectar-mail-masked.svg")
sha256sums=('482c7eb1af2ed98617dcd6e1926fea91daf2a69ffa5e169e64b0a45907a01f8f'
            '44aeea5bc6ad56378aa035af97c96eb5496a4d775233a6110d855bf16ed1a83c'
            'f0e0083d21e8648d367a47e61d762c7ffd84e27d857749a38b499b2cd47341cf')

package() {
    install -Dm755 "$_pkgname-$pkgver.AppImage" "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 "com.flectar.mail-$pkgver.desktop" \
        "$pkgdir/usr/share/applications/com.flectar.mail.desktop"
    install -Dm644 "com.flectar.mail-$pkgver.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.flectar.mail.svg"
}
