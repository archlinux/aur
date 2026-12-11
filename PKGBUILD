# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
pkgname=beam-tv-git
_pkgname=beam-tv
pkgver=r112.11e6655
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google, Chromecast and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/eyadsibai/beam-tv"
license=('MIT')
# The same programs as the Homebrew formula and the Nix flake; docs/install.md says what each is for
depends=('python' 'uv' 'jq' 'bash' 'ffmpeg' 'yt-dlp' 'iproute2')
makedepends=('git' 'go')
checkdepends=()
optdepends=(
  'avahi: find LG TVs automatically (LGwebOSTV.local)'
  'sunshine: use the TV as a wireless Hyprland monitor (tv-screen)'
  'hyprland: wireless monitor (tv-screen)'
  'ufw: beam firewall'
  'libcec: control the TV this computer is plugged into, over HDMI-CEC (cectv)'
  "mpv: watch the LG TV's screen (lgtv peek)"
  "openssh: read LG Developer Mode's token (lgtv devmode)"
  'qrencode: a QR code for the phone remote (beam web)'
  'soco-cli: beam sonos commands beyond volume, mute and playback'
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

build() {
  cd "$_pkgname/core"
  # Arch's Go packaging guidelines: the system's flags, a PIE, no network
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o beam-core ./cmd/beam-core
}

check() {
  cd "$_pkgname"
  (cd core && go test ./...)
  python -B -m unittest discover -s tests
  # The same contract tests, against the Go beam-core
  BEAM_IMPL=go BEAM_CORE="$PWD/core/beam-core" python -B -m unittest discover -s tests/contract
}

package() {
  cd "$_pkgname"
  # The scripts find their shared modules at ../share/beam next to their real path
  # (chromecast.py among them: a uv script, so uv fetches pychromecast when it's first used),
  # so they live together under /usr/lib and /usr/bin holds links to them.
  local lib="$pkgdir/usr/lib/$_pkgname" f t
  install -Dm644 -t "$lib/share/beam" .local/share/beam/*.py .local/share/beam/*.html .local/share/beam/*.lock
  # dlna runs beam-core when it's beside it (the Go core; see core/); not linked into /usr/bin
  install -Dm755 core/beam-core "$lib/bin/beam-core"
  install -d "$pkgdir/usr/bin"
  for f in .local/bin/*; do
    t=${f##*/}
    if [[ $t == *.lock ]]; then install -Dm644 "$f" "$lib/bin/$t"; continue; fi
    install -Dm755 "$f" "$lib/bin/$t"
    if [[ -f $f.lock ]]; then
      # A uv script: uv reads its lock (the versions CI tested) beside the path it runs,
      # so /usr/bin runs the real file rather than linking to it
      printf '#!/bin/sh\nexec /usr/lib/%s/bin/%s "$@"\n' "$_pkgname" "$t" >"$pkgdir/usr/bin/$t"
      chmod 755 "$pkgdir/usr/bin/$t"
    else
      ln -s "/usr/lib/$_pkgname/bin/$t" "$pkgdir/usr/bin/$t"
    fi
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
