# Maintainer: executter <executter at hotmail dot com>
# Contributor: Fabio Chelly <fabio at chelly dot net>
pkgname=bankperfect-bin
pkgver=9.13.0
pkgrel=1
pkgdesc='Personal bank account manager: transactions, reconciliation, budgets and reports (binary release)'
arch=('x86_64')
url="https://github.com/fabiochelly/bankperfect"
# BankPerfect is MIT licensed; the other licenses are those of the
# components linked into the binary (see THIRD-PARTY-LICENSES.txt).
license=('MIT' 'Apache-2.0' 'BSD-2-Clause' 'BSD-3-Clause' 'Bitstream-Vera'
         'CC0-1.0' 'CDLA-Permissive-2.0' 'ISC' 'LicenseRef-Ubuntu-font-1.0'
         'MPL-2.0' 'OFL-1.1' 'Unicode-3.0' 'Zlib')
# Many are loaded at run time (dlopen): namcap does not see them.
depends=('dbus' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libstdc++'
         'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland' 'xdg-desktop-portal'
         'xdg-utils')
optdepends=('vulkan-driver: Vulkan rendering, OpenGL is used otherwise'
            'zenity: file dialogs without an XDG portal backend')
provides=('bankperfect')
conflicts=('bankperfect')
# Keep the upstream binary as released (already stripped)
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/bankperfect-$pkgver-linux-x86_64.tar.gz")
sha256sums=('eebe02f8f3b5b5155892c90d02a457620e04d5fc048b276f6ec4fc10060b226b')

package() {
  cd "bankperfect-$pkgver-linux-x86_64"
  install -Dm755 bankperfect "$pkgdir/usr/bin/bankperfect"
  install -Dm644 bankperfect.desktop "$pkgdir/usr/share/applications/bankperfect.desktop"
  install -Dm644 bankperfect-mime.xml "$pkgdir/usr/share/mime/packages/bankperfect.xml"
  for s in 16 32 48 64 128 256 512; do
    install -Dm644 "icons/bankperfect-$s.png" "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/bankperfect.png"
  done
  install -Dm644 icons/bankperfect.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/bankperfect.svg"
  local _lic="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE -t "$_lic"
  # One file per component: namcap expects a file per license
  csplit -s -z -f "$_lic/third-party-" -b '%03d.txt' \
    THIRD-PARTY-LICENSES.txt '/^=\{80\}$/' '{*}'
}
