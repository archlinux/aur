pkgname=iphone-control
pkgver=0.6.4
pkgrel=1
pkgdesc="Controls iPhones and iPads over USB or Wi-Fi"
arch=('x86_64')
url="https://github.com/Derrors/iphone-control"
license=('MIT')
depends=('glibc' 'libgcc' 'usbmuxd')
makedepends=('cargo')
optdepends=('claude-code: run Claude Code tasks from the web viewer'
            'ffmpeg: encode the live screen as H.264'
            'openai-codex: run Codex tasks from the web viewer'
            'systemd: run the daemon as a user service')
conflicts=('iphone-control-git' 'iphone-control-bin')
options=('!debug' '!lto')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('fdd29decdb26174244e26d3322ecd84644b5b6bccf3664df1fcd0e3e924c63ba')

prepare() {
  cd "iphone-control-${pkgver}"
  cargo fetch --locked
}

build() {
  cd "iphone-control-${pkgver}"
  unset ICTL_UPDATE_PUBLISHER
  cargo build --release --locked --offline -p iphone-control
}

package() {
  cd "iphone-control-${pkgver}"
  install -Dm755 target/release/iphone-control "${pkgdir}/usr/bin/iphone-control"
  install -Dm644 LICENSE THIRD_PARTY.md -t "${pkgdir}/usr/share/licenses/${pkgname}"

  export IPHONE_CONTROL_LANG=en
  local cmd="${pkgdir}/usr/bin/iphone-control"
  "$cmd" completions bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/iphone-control"
  "$cmd" completions zsh | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_iphone-control"
  "$cmd" completions fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/iphone-control.fish"
}
