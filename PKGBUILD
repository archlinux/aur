# Maintainer: NeySlim <4509984+NeySlim@users.noreply.github.com>
# The AUR package of the Jaggermail beta: it repackages the prebuilt Arch package of a GitHub release.
# scripts/release/linux/update-aur.sh rewrites pkgver and sha256sums for a built package; edit the rest here.
pkgname=jaggermail-bin
_pkgname=jaggermail
_upstreamrel=1
pkgver=2.2.20beta263561000
pkgrel=1
pkgdesc='Mail, calendar, contacts and tasks for Microsoft 365, Gmail and IMAP (beta)'
arch=('x86_64')
url='https://github.com/NeySlim/jaggermail'
license=('GPL-3.0-only AND Apache-2.0 AND BSD-3-Clause AND MIT')
depends=(
  'gtk4>=1:4.20'
  'libadwaita>=1:1.8'
  'webkitgtk-6.0'
  'pango'
  'cairo'
  'gdk-pixbuf2'
  'fontconfig'
  'libsecret'
  'libcanberra'
  'libpulse'
  'icu'
  'openssl'
  'glibc>=2.38'
  'gcc-libs'
  'ca-certificates'
  'hicolor-icon-theme'
)
optdepends=(
  'kwallet: Secret Service provider on KDE Plasma; the app needs one with an unlocked default collection'
  'gnome-keyring: Secret Service provider on GNOME and other desktops'
  'sound-theme-freedesktop: notification and reminder sounds'
  'xdg-desktop-portal: file pickers, opening links and global shortcuts'
  'xdg-desktop-portal-kde: the portal backend on KDE Plasma'
  'xdg-desktop-portal-gnome: the portal backend on GNOME'
  'noto-fonts-emoji: color emoji'
  'noto-fonts-cjk: Chinese, Japanese and Korean text'
  'ttf-liberation: metric-compatible Arial, Times New Roman and Courier New for messages that name them'
  'webp-pixbuf-loader: WebP pictures in messages'
  'enchant: spell checking in the composer'
  'hunspell-en_us: English dictionary for spell checking'
  'krb5: Kerberos (GSSAPI) sign-in'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# The Native AOT executable and the bundled libraries are already stripped; makepkg must not alter them.
options=('!strip' '!debug' '!zipman' '!emptydirs' '!lto')
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_upstreamrel-x86_64.pkg.tar.zst")
sha256sums=('818785fd505afa14715fbc0b72c6fb26c990398fd4ce4d8da50209793928f328')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}
