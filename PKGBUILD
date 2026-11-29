# Contributor: David Barri <japgolly@gmail.com>
# Maintainer: Bink
pkgname=atomicwallet
pkgver=2.106.12
pkgrel=1
pkgdesc="Crypto wallet for buying, staking and swapping over 1000+ coins and tokens."
arch=('x86_64')
url="https://atomicwallet.io"
license=('LicenseRef-AtomicWallet')
depends=(
  alsa-lib
  at-spi2-core
  atk
  cairo
  dbus
  expat
  gcc-libs
  glib2
  glibc
  gtk3
  hicolor-icon-theme
  libcups
  libx11
  libxcb
  libxcomposite
  libxdamage
  libxext
  libxfixes
  libxkbcommon
  libxrandr
  mesa
  nspr
  nss
  pango
  systemd-libs
)
options=('!debug')
source=("https://releases.atomicwallet.io/AtomicWallet-$pkgver.rpm")
b2sums=('b1c106f81225f8ed6f58581378512662dbaf1deba84bd5f3225359c8db4889e3b7156f6f7277a2b6e870a1516aaf9a4588c30b763493a10d3c2c3f702e1e879c')

package() {
  mv opt usr "$pkgdir"

  install -d "$pkgdir/usr/bin"
  ln -s "../../opt/Atomic Wallet/atomic" "$pkgdir/usr/bin/atomicwallet"

  install -d "$pkgdir/usr/share/licenses/$pkgname"
  cat > "$pkgdir/usr/share/licenses/$pkgname/LICENSE" <<'EOF'
Atomic Wallet is proprietary, closed-source freeware from atomicwallet.io.
Use of the software is subject to the terms published at
https://atomicwallet.io
EOF

  # Third-party licences shipped with the bundled Electron runtime.
  install -Dm644 "$pkgdir/opt/Atomic Wallet/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm644 "$pkgdir/opt/Atomic Wallet/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
