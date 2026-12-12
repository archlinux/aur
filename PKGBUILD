pkgname=polaris-gamestream-bin
pkgver=1.5.0.1
pkgrel=1
pkgdesc="Linux-first game streaming host"
arch=('x86_64')
url="https://github.com/papi-ux/polaris"
license=('GPL3')
depends=('avahi' 'bash' 'boost-libs' 'curl' 'grim' 'labwc' 'libayatana-appindicator' 'libboost_filesystem.so=1.92.0-64' 'libboost_locale.so=1.92.0-64' 'libboost_log.so=1.92.0-64' 'libboost_program_options.so=1.92.0-64' 'libboost_thread.so=1.92.0-64' 'libcap' 'libdrm' 'libei' 'libevdev' 'libmfx' 'libnotify' 'libpulse' 'libva' 'libx11' 'libxcb' 'libxfixes' 'libxi' 'libxrandr' 'libxtst' 'mesa' 'miniupnpc' 'numactl' 'openssl' 'opus' 'pipewire' 'python' 'udev' 'util-linux' 'vulkan-icd-loader' 'wayland' 'which' 'wlr-randr' 'xorg-xdpyinfo' 'xorg-xwayland')

# Gamescope Stream is opt-in. The default headless_stream/Private Stream path
# needs neither: the units shipped below are only started if the user enables
# polaris-gamescope.service instead of the packaged polaris.service.
optdepends=('gamescope: Gamescope Stream (polaris-gamescope.service); one of the two capture paths that can carry HDR'
            'xdg-desktop-portal: ScreenCast portal that Gamescope Stream captures through')

# >>> BEGIN generated sources (rewritten by .github/workflows/deploy.yml) >>>
source=(
  "Polaris-arch-x86_64-${pkgver}.pkg.tar.zst::https://github.com/papi-ux/polaris/releases/download/v${pkgver}/Polaris-arch-x86_64.pkg.tar.zst"
  "polaris-gamescope-idle.sh::https://raw.githubusercontent.com/papi-ux/polaris/v${pkgver}/scripts/install/lib/polaris-gamescope-idle.sh"
  "polaris-wait-gamescope.sh::https://raw.githubusercontent.com/papi-ux/polaris/v${pkgver}/scripts/install/lib/polaris-wait-gamescope.sh"
  "polaris-seed-config.sh::https://raw.githubusercontent.com/papi-ux/polaris/v${pkgver}/scripts/install/lib/polaris-seed-config.sh"
  "polaris-start.sh.in::https://raw.githubusercontent.com/papi-ux/polaris/v${pkgver}/scripts/install/lib/polaris-start.sh.in"
  "polaris-gamescope-idle.service"
  "polaris-gamescope.service"
  "polaris.conf.gamescope-stream.example"
  "README.gamescope"
)
noextract=("Polaris-arch-x86_64-${pkgver}.pkg.tar.zst")
sha256sums=(
  '77cdb7fc8bf95c13c7dfddadf28ef3f6c039d3181ee7df993cd9f44ef365f6a4'
  '5624a06e2507d06915a3df15a0fe2a1a1c3d46f9d21e4919d681a0060256b99b'
  '27fae7f9855014de720cdf1ccb6da3ba1d65d3f394c4ad455f2745fa27fa119a'
  'f635c147fa32badf28e9d8b1eb12cdff87b0fecdb06a50e8f621e255e058cffa'
  '7a481bebf9e87883459142f130150c792ccdd67f0dc04251c3914826ead59467'
  '4d5481fd0f31cf9cc712f757b145e2b0a96df97be83b65fa2283c89af9107541'
  '9b7c70c1272848fc9f128ade2fc6230baf808d2a4d09c38e1462c9eaf1088ccd'
  'a3c303b19b3bba08f7c481a60a6a6136c3d5329fc85e71781a7c638fa6ef63d5'
  '48cf1d3676690a6cbb2af828da9be533fef2e864bcd4280e7c93a87154cb5480'
)
# <<< END generated sources <<<

install=polaris-gamestream-bin.install

package() {
  bsdtar -xf "Polaris-arch-x86_64-${pkgver}.pkg.tar.zst" -C "$pkgdir"
  # ensure no pacman metadata leaks
  find "$pkgdir" -name ".PKGINFO" -delete
  find "$pkgdir" -name ".BUILDINFO" -delete
  find "$pkgdir" -name ".MTREE" -delete
  find "$pkgdir" -name ".INSTALL" -delete

  # --- Gamescope Stream stack ---------------------------------------------
  # Polaris attaches to an idle gamescope-0 and calls
  # `systemctl --user restart polaris-gamescope-idle.service` by that exact
  # name, so the unit name is not ours to choose. The upstream binary package
  # ships polaris-gamescope-session and polaris-gamescope-runtime-lib.sh but
  # not the idle helper, the wait helper, the launcher, or any unit; these come
  # from scripts/install at the release tag.
  install -Dm755 polaris-gamescope-idle.sh "$pkgdir/usr/bin/polaris-gamescope-idle"
  install -Dm755 polaris-wait-gamescope.sh "$pkgdir/usr/bin/polaris-wait-gamescope"
  install -Dm755 polaris-seed-config.sh "$pkgdir/usr/bin/polaris-seed-config.sh"

  # polaris-start is a template: it must point at the packaged binary and at
  # the seed file installed below.
  sed -e "s|@POLARIS_BIN@|/usr/bin/polaris|g" \
      -e "s|@CONF_SEED@|/usr/share/polaris/polaris.conf.gamescope-stream.example|g" \
      polaris-start.sh.in > polaris-start
  install -Dm755 polaris-start "$pkgdir/usr/bin/polaris-start"

  install -Dm644 polaris-gamescope-idle.service "$pkgdir/usr/lib/systemd/user/polaris-gamescope-idle.service"
  install -Dm644 polaris-gamescope.service "$pkgdir/usr/lib/systemd/user/polaris-gamescope.service"
  install -Dm644 polaris.conf.gamescope-stream.example "$pkgdir/usr/share/polaris/polaris.conf.gamescope-stream.example"
  install -Dm644 README.gamescope "$pkgdir/usr/share/doc/$pkgname/README.gamescope"
}
