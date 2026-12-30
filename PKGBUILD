pkgname=iphone-control-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Controls iPhones and iPads over USB or Wi-Fi (binary release)"
arch=('x86_64')
url="https://github.com/Derrors/iphone-control"
license=('MIT')
depends=('glibc' 'libgcc' 'usbmuxd')
optdepends=('claude-code: run Claude Code tasks from the web viewer'
            'ffmpeg: encode the live screen as H.264'
            'openai-codex: run Codex tasks from the web viewer'
            'systemd: run the daemon as a user service')
provides=("iphone-control=${pkgver}")
conflicts=('iphone-control' 'iphone-control-git')
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/iphone-control-v${pkgver}-linux-x86_64.tar.gz")
sha256sums=('51163c25d2a052bb6d15fd561ee9848487378acd1a4b3f338f0824ac7cea0984')

prepare() {
  cd "iphone-control-v${pkgver}-linux-x86_64"
  # The updater accepts only owner/repo. Clear the separator without changing the ELF layout.
  grep -aFq Derrors/iphone-control iphone-control || return 1
  LC_ALL=C sed -i 's|Derrors/iphone-control|Derrors-iphone-control|g' iphone-control
}

package() {
  cd "iphone-control-v${pkgver}-linux-x86_64"
  install -Dm755 iphone-control "${pkgdir}/usr/bin/iphone-control"
  install -Dm644 LICENSE THIRD_PARTY.md -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 THIRD_PARTY_LICENSES.html -t "${pkgdir}/usr/share/licenses/${pkgname}"

  export IPHONE_CONTROL_LANG=en
  local cmd="${pkgdir}/usr/bin/iphone-control"
  "$cmd" completions bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/iphone-control"
  "$cmd" completions zsh | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_iphone-control"
  "$cmd" completions fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/iphone-control.fish"
}
