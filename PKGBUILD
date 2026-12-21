# Contributor: David Barri <japgolly@gmail.com>
# Maintainer: Bink
pkgname=atomicwallet
pkgver=2.106.13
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
b2sums=('dfde74d9a652396a9605fced5659bfcaf99d193570c0e4a3e5e9cc3f4caa6796eb6847619c16bb52f70256811d1ff5c110b5ce7643e468a425b5ece12c48433a')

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
