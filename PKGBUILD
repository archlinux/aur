# Maintainer: WodeCC <karentia@maoertech.cn>
#
# Repackages the official Linux .deb built by .github/workflows/release-desktop.yml.
# pkgver and sha256sums are rewritten by .github/workflows/publish-aur.yml on every release;
# this file is the only source of the AUR repository (the workflow regenerates .SRCINFO).
pkgname=wodecc-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="WodeCC desktop client: cloud Claude Code / Codex workspace that reads and edits your local projects"
arch=('x86_64')
url="https://wodecc.com"
license=('LicenseRef-proprietary')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
provides=('wodecc')
conflicts=('wodecc')
options=('!strip' '!debug')
source=("WodeCC-${pkgver}-linux-x64.deb::https://api.wodecc.com/downloads/WodeCC-${pkgver}-linux-x64.deb")
noextract=("WodeCC-${pkgver}-linux-x64.deb")
sha256sums=('77d7fe4f9899119439da52bc26d593d5b7d74d7f01a64e873da06cd727b901fb')

package() {
  cd "$srcdir"
  bsdtar -xf "WodeCC-${pkgver}-linux-x64.deb"
  # Same layout as the .deb: Tauri resolves its resource dir from productName (/usr/lib/WodeCC).
  bsdtar -xf data.tar.* -C "$pkgdir"
  # pacman owns updates: the client hides its own "download new installer" prompt when this exists.
  install -Dm644 /dev/null "$pkgdir/usr/lib/WodeCC/updates-via-package-manager"
  sed -i 's/^Categories=$/Categories=Development;/' "$pkgdir/usr/share/applications/WodeCC.desktop"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" <<'EOF'
WodeCC is proprietary software. Use is governed by the Terms of Service:
https://wodecc.com/en/terms/
EOF
}
