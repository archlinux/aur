# AUR / release PKGBUILD. Maintainer: ibra-kdbra <135609275+ibra-kdbra@users.noreply.github.com>
# Building from a local checkout instead (what CI does): makepkg -p PKGBUILD.local
pkgname=proton-vpn-qt
_repo=protonvpn-qt  # GitHub names the tarball folder after the repo
pkgver=0.1.1
pkgrel=1
pkgdesc="ProtonVPN Qt (protonvpn-qt): unofficial Qt client for Proton VPN, built on Proton's own Linux libraries (not the CLI)"
arch=(any)
url="https://github.com/ibra-kdbra/protonvpn-qt"
license=(GPL-3.0-or-later)
depends=('python>=3.12' pyside6 qt6-svg 'python-proton-vpn-api-core>=6.1' 'python-proton-vpn-api-core<7' python-proton-keyring-linux)
optdepends=('inter-font: the interface font (Noto Sans otherwise)'
            'proton-vpn-daemon: split tunneling'
            'gnome-keyring: Secret Service keyring (or KWallet)'
            'qt6-wayland: run as a native Wayland client (XWayland otherwise)'
            'gnome-shell-extension-appindicator: tray icon on GNOME')
checkdepends=(python-pytest python-pyxdg qt6-tools)   # pyxdg: Proton then honours XDG_RUNTIME_DIR; qt6-tools: lrelease
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('cabb80df173078b5dfe28f2f4a6ff9f42956e0dd8eea652fa17568277f260bba')

check() {
  cd "$_repo-$pkgver"
  # Fails the build if Proton's libraries changed something this app relies on.
  # Clean builds (chroots, CI) have no /run/user/$UID; the tests also never touch the builder's
  # own cache or config: Proton's libraries write to all three.
  local run="$srcdir/xdg"
  install -d -m700 "$run/runtime" "$run/cache" "$run/config"
  XDG_RUNTIME_DIR="$run/runtime" XDG_CACHE_HOME="$run/cache" XDG_CONFIG_HOME="$run/config" \
    PYTHONPATH=src QT_QPA_PLATFORM=offscreen python -m pytest -q tests/
}

package() {
  cd "$_repo-$pkgver"
  local site; site=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir$site"
  cp -r src/proton_vpn_qt "$pkgdir$site/"
  find "$pkgdir$site" -name __pycache__ -prune -exec rm -rf {} +
  # packaged bytecode, owned by the package: nothing is left behind when it is removed
  python -m compileall -q -s "$pkgdir" -p / "$pkgdir$site/proton_vpn_qt"
  install -Dm755 packaging/proton-vpn-qt "$pkgdir/usr/bin/proton-vpn-qt"
  install -Dm644 packaging/proton-vpn-qt.desktop "$pkgdir/usr/share/applications/proton-vpn-qt.desktop"
  install -Dm644 src/proton_vpn_qt/assets/icons/app.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/proton-vpn-qt.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
