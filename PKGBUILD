# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=veasel-code-bin
pkgver=0.165.0.next.0
pkgrel=1
pkgdesc="Veasel Code terminal CLI and TUI (not the Desktop app)"
arch=('x86_64')
url="https://veasel.dev"
license=('MIT')
depends=('glibc')
provides=('veasel' 'veasel-code')
conflicts=('veasel-code')
options=('!debug' '!strip')
_tag="v${pkgver//.next./-next.}"
source=(
  "veasel-Linux.tar.gz::https://github.com/veasel-labs/veasel/releases/download/${_tag}/veasel-Linux.tar.gz"
  "LICENSE::https://raw.githubusercontent.com/veasel-labs/veasel/${_tag}/LICENSE"
  "veasel-serve.service"
)
noextract=('veasel-Linux.tar.gz')
sha256sums=(
  '7f2847c9bfa838076c5d4b6163cb80e0e20b2506b7158d76e20203591666bded'
  'e150ff1e9cd21b388ec966f3d77ed4731e86e4731b17f127e879f72ff5b2e3d5'
  '355d8870833115ab6f5cdf301ac56bdee3ed67c59b11f2a83b03559d912d117c'
)

package() {
  local bundle="${srcdir}/veasel-bundle"
  install -d "${bundle}"
  tar -xzf "${srcdir}/veasel-Linux.tar.gz" -C "${bundle}" veasel veasel-tui build.json
  if tar -tzf "${srcdir}/veasel-Linux.tar.gz" | grep -Fx veasel-tui.desktop >/dev/null; then
    tar -xzf "${srcdir}/veasel-Linux.tar.gz" -C "${bundle}" veasel-tui.desktop
    install -Dm644 "${bundle}/veasel-tui.desktop" "${pkgdir}/usr/share/applications/veasel-tui.desktop"
  fi
  install -Dm755 "${bundle}/veasel" "${pkgdir}/usr/lib/veasel-code/veasel"
  install -Dm755 "${bundle}/veasel-tui" "${pkgdir}/usr/lib/veasel-code/veasel-tui"
  install -Dm644 "${bundle}/build.json" "${pkgdir}/usr/share/veasel-code/build.json"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/veasel-serve.service" "${pkgdir}/usr/lib/systemd/user/veasel-serve.service"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/veasel-code/veasel "${pkgdir}/usr/bin/veasel"
}
