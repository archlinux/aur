# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
pkgname=beam-tv-git
_pkgname=beam-tv
pkgver=r90.a7ed4ec
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux"
arch=('any')
url="https://github.com/eyadsibai/beam-tv"
license=('MIT')
depends=('python' 'uv' 'jq' 'bash' 'ffmpeg' 'yt-dlp')
makedepends=('git')
checkdepends=()
optdepends=(
  'avahi: find LG TVs automatically (LGwebOSTV.local)'
  'soco-cli: Sonos volume control (BEAM_SONOS)'
  'sunshine: use the TV as a wireless Hyprland monitor (tv-screen)'
  'hyprland: wireless monitor (tv-screen)'
  'ufw: beam firewall'
  'android-tools: Android/Google TV apps list and text typing over ADB (optional)'
  'libcec: control the TV this computer is plugged into, over HDMI-CEC (cectv)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
install=beam-tv.install
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

check() {
  cd "$_pkgname"
  python -B -m unittest discover -s tests
}

package() {
  cd "$_pkgname"
  # The scripts find their shared modules at ../share/beam next to their real path,
  # so they live together under /usr/lib and /usr/bin holds links to them.
  local lib="$pkgdir/usr/lib/$_pkgname"
  install -Dm755 -t "$lib/bin" .local/bin/*
  install -Dm644 -t "$lib/share/beam" .local/share/beam/*.py .local/share/beam/*.html
  install -d "$pkgdir/usr/bin"
  for f in .local/bin/*; do
    ln -s "/usr/lib/$_pkgname/bin/${f##*/}" "$pkgdir/usr/bin/${f##*/}"
  done

  # Omarchy bar plugin: per user, copied in by the user (see the install message)
  local plugin=.config/omarchy/plugins/eyad.beam
  find "$plugin" -type f -printf '%P\n' | while IFS= read -r f; do
    install -Dm644 "$plugin/$f" "$pkgdir/usr/share/$_pkgname/omarchy-plugin/$f"
  done

  install -Dm644 -t "$pkgdir/usr/share/$_pkgname/examples" examples/config
  install -Dm644 -t "$pkgdir/usr/share/$_pkgname/examples/scenes" examples/scenes/*
  # The agent skill, for AI agents to drive Beam (copy it into the agent's skills folder)
  install -Dm644 -t "$pkgdir/usr/share/$_pkgname/skills/beam" skills/beam/SKILL.md
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" examples/systemd/lgtv-devmode-renew.{service,timer}
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" examples/systemd/beam-mpris.service
  sed -i 's|%h/.local/bin/beam|/usr/bin/beam|' "$pkgdir/usr/lib/systemd/user/lgtv-devmode-renew.service"
  sed -i 's|%h/.local/bin/beam|/usr/bin/beam|' "$pkgdir/usr/lib/systemd/user/beam-mpris.service"
  # Tab completion (bash-completion loads a file per command, so each links to beam's)
  local bashc="$pkgdir/usr/share/bash-completion/completions"
  install -Dm644 .local/share/bash-completion/completions/beam "$bashc/beam"
  for t in lgtv samsungtv androidtv cectv cast tv-screen dlna; do ln -s beam "$bashc/$t"; done
  install -Dm644 .local/share/zsh/site-functions/_beam "$pkgdir/usr/share/zsh/site-functions/_beam"
  install -Dm644 -t "$pkgdir/usr/share/fish/vendor_completions.d" .config/fish/completions/*.fish

  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
