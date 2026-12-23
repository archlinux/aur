# Maintainer: oysterAV contributors
# shellcheck disable=SC2034
pkgname=oysterav
pkgver=0.28.2
pkgrel=1
pkgdesc="Linux security orchestrator: oyst-cli backend + oysterAV GTK4 GUI"
arch=('any')
url="https://github.com/asafelobotomy/oysterAV"
license=('GPL-3.0-or-later')
depends=(
  'python'
  'python-click'
  'python-cryptography'
  'python-pydantic'
  'python-defusedxml'
  'python-gobject'
  'libnotify'
  'gtk4'
  'libadwaita'
  'polkit'
  'clamav'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
optdepends=(
  'rkhunter: rootkit checks'
  'chkrootkit: rootkit checks'
  'unhide: hidden process and port checks'
  'lynis: hardening audits'
  'inotify-tools: maldet real-time monitoring'
  'fail2ban: SSH brute-force protection'
  'ufw: firewall tab (or firewalld)'
  'opensnitch: Apps going online (which apps may connect out)'
  'python-grpcio: read OpenSnitch rules (opensnitch pulls it in)'
  'pacman-contrib: checks waiting updates against the package servers'
  'yara: extra Linux malware rules (oyst-cli yara on)'
  'bubblewrap: open downloaded apps and scripts in a sandbox (oyst-cli sandbox run)'
  'uq: security tile and Settings page in the uQ desktop'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1eaf603df496137dc6c958f704fe57d41012b31401cef2038b9a87a150ddd42d')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

build() {
  cd "oysterAV-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "oysterAV-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm755 /dev/stdin "$pkgdir/usr/lib/oysterav/oyst-helper" <<'EOF'
#!/usr/bin/python3 -I
from oyst_core.privileged.oyst_helper import main
main()
EOF
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/oysterav/oyst-helper "$pkgdir/usr/bin/oyst-helper"

  install -Dm644 packaging/oysterav/io.github.asafelobotomy.OysterAV.desktop \
    "$pkgdir/usr/share/applications/io.github.asafelobotomy.OysterAV.desktop"
  # Dolphin's "Scan with oysterAV" on files and folders.
  install -Dm644 packaging/oysterav/oysterav-scan.desktop \
    "$pkgdir/usr/share/kio/servicemenus/oysterav-scan.desktop"
  # Dolphin's "Open in a sandbox" on AppImages, programs and scripts.
  install -Dm644 packaging/oysterav/oysterav-sandbox.desktop \
    "$pkgdir/usr/share/kio/servicemenus/oysterav-sandbox.desktop"
  install -Dm644 packaging/oysterav/io.github.asafelobotomy.OysterAV.metainfo.xml \
    "$pkgdir/usr/share/metainfo/io.github.asafelobotomy.OysterAV.metainfo.xml"
  install -Dm644 packaging/polkit/io.github.asafelobotomy.policy \
    "$pkgdir/usr/share/polkit-1/actions/io.github.asafelobotomy.policy"

  # Tamper protection: the guard's units and the root-owned state folders.
  install -Dm644 -t "$pkgdir/usr/lib/systemd/system" \
    packaging/systemd/oysterav-guard.service packaging/systemd/oysterav-guard.timer \
    packaging/systemd/oysterav-rootkit.service packaging/systemd/oysterav-rootkit.timer \
    packaging/systemd/oysterav-integrity.service packaging/systemd/oysterav-integrity.timer \
    packaging/systemd/background.slice
  install -Dm644 packaging/systemd/oysterav.tmpfiles "$pkgdir/usr/lib/tmpfiles.d/oysterav.conf"

  # Threat alerts: shown the moment there is one, and at sign-in for what happened before.
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" \
    packaging/systemd/oysterav-alerts.service packaging/systemd/oysterav-alerts.path
  install -d "$pkgdir/usr/lib/systemd/user/default.target.wants"
  ln -s ../oysterav-alerts.path "$pkgdir/usr/lib/systemd/user/default.target.wants/oysterav-alerts.path"
  install -Dm644 packaging/oysterav/oysterav-alerts.desktop \
    "$pkgdir/etc/xdg/autostart/oysterav-alerts.desktop"

  # uQ integration (inert without uQ): uq/README.md lists what each file adds.
  install -Dm644 -t "$pkgdir/usr/share/uq/shell/widgets/oysterav" uq/widgets/oysterav/*
  install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/oysterav-security" \
    uq/pages/oysterav-security/*
  install -Dm644 uq/diag/oysterav.toml "$pkgdir/usr/share/uq/diag/oysterav.toml"

  for size in 16 32 48 128 256; do
    install -Dm644 "branding/hicolor/${size}x${size}/apps/oysterav.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/oysterav.png"
  done
  install -Dm644 branding/hicolor/512x512/apps/oysterav.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/oysterav.png"
}
