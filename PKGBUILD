pkgname=iphone-control-git
pkgver=0.5.5.r0.ga6d86af
pkgrel=1
pkgdesc="Controls iPhones and iPads over USB or Wi-Fi (git version)"
arch=('x86_64')
url="https://github.com/Derrors/iphone-control"
license=('MIT')
depends=('glibc' 'libgcc' 'usbmuxd')
makedepends=('git' 'cargo')
optdepends=('claude-code: run Claude Code tasks from the web viewer'
            'ffmpeg: encode the live screen as H.264'
            'openai-codex: run Codex tasks from the web viewer'
            'systemd: run the daemon as a user service')
provides=("iphone-control=${pkgver}")
conflicts=('iphone-control' 'iphone-control-bin')
options=('!debug' '!lto')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd iphone-control
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd "iphone-control"
  cargo fetch --locked
}

build() {
  cd "iphone-control"
  unset ICTL_UPDATE_PUBLISHER
  cargo build --release --locked --offline -p iphone-control
}

package() {
  cd "iphone-control"
  install -Dm755 target/release/iphone-control "${pkgdir}/usr/bin/iphone-control"
  install -Dm644 LICENSE THIRD_PARTY.md -t "${pkgdir}/usr/share/licenses/${pkgname}"

  export IPHONE_CONTROL_LANG=en
  local cmd="${pkgdir}/usr/bin/iphone-control"
  "$cmd" completions bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/iphone-control"
  "$cmd" completions zsh | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_iphone-control"
  "$cmd" completions fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/iphone-control.fish"
}
