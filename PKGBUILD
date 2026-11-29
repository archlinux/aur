# Maintainer: Artem Shustrov <shustrov_a at inbox dot ru>
# Upstream release list: https://gigacode.ru/jarvis/versions (CLI_LINUX)
pkgname=gigacode-cli-bin
pkgver=26.11.141
pkgrel=1
pkgdesc='GigaCode AI assistant for the terminal'
arch=('x86_64')
url='https://gitverse.ru/services/gigacode?instruction_ide=cli'
license=('unknown')
depends=('bash' 'coreutils' 'glib2' 'glibc' 'libatomic' 'libgcc' 'libsecret' 'libstdc++')
optdepends=('git: Git integration' 'xdg-utils: Open links in the browser')
provides=("gigacode-cli=${pkgver}")
conflicts=('gigacode-cli')
options=('!strip' '!debug')
source=("https://gigacode.ru/plugins/gigacode-cli-linux-${pkgver}.tar.gz")
sha256sums=('81f7c053fe69a2e7d7dd3690cd00d71c4b249e5a7b661c86b6a85c7d58615372')

package() {
  local upstream="${srcdir}/gigacode"
  local dest="${pkgdir}/opt/gigacode-cli"

  install -dm755 "${dest}" "${pkgdir}/usr/bin" "${pkgdir}/usr/share/licenses"
  cp -R --preserve=mode,timestamps "${upstream}"/{action-bin,bin,lib,licenses,native,runtime} "${dest}/"
  # The upstream launcher resolves the symlink to locate its bundled runtime.
  ln -s ../../opt/gigacode-cli/bin/gigacode "${pkgdir}/usr/bin/gigacode"
  ln -s ../../../opt/gigacode-cli/licenses "${pkgdir}/usr/share/licenses/${pkgname}"
}
