# Maintainer: D. Can Celasun <can[at]dcc[dot]im>

pkgname=visual-studio-code-insiders-bin
_pkgname=visual-studio-code-insiders
pkgver=1797639372
pkgrel=2
pkgdesc="Visual Studio Code Insiders (vscode): Editor for building and debugging modern web and cloud applications (official binary version)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://code.visualstudio.com/"
license=('custom: commercial')
provides=('code-insiders' 'vscode-insiders')
conflicts=('code-insiders')
# Upstream has signature verification for extensions and stripping breaks it
# See https://github.com/microsoft/vscode/issues/223455#issuecomment-2610001754
options=(!strip)
install=$pkgname.install
# lsof: needed for terminal splitting, see https://github.com/Microsoft/vscode/issues/62991
# xdg-utils: needed for opening web links with xdg-open
depends=(libxkbfile gnupg gtk3 libsecret nss libgcc libstdc++ libnotify libxss glibc lsof shared-mime-info xdg-utils alsa-lib)
optdepends=('glib2: Needed for move to trash functionality'
            'libdbusmenu-glib: Needed for KDE global menu'
            'org.freedesktop.secrets: Needed for settings sync'
             # See https://github.com/MicrosoftDocs/live-share/issues/4650
            'icu69: Needed for live share'
            # See https://code.visualstudio.com/docs/agents/run/agent-sandboxing#_check-platform-availability
            'bubblewrap: Agent host sandboxing' 'socat: Agent host sandboxing'
            )
source=(${_pkgname}-bin.sh)
source_x86_64=(code_x64_1797639372.deb::https://vscode.download.prss.microsoft.com/dbazure/download/insider/c8a9e84ff2ee7145a054e64601e1e08d43ac3951/code-insiders_1.152.0-1797639372_amd64.deb)
source_aarch64=(code_arm64_1797639318.deb::https://vscode.download.prss.microsoft.com/dbazure/download/insider/c8a9e84ff2ee7145a054e64601e1e08d43ac3951/code-insiders_1.152.0-1797639318_arm64.deb)
source_armv7h=(code_armhf_1796981001.deb::https://vscode.download.prss.microsoft.com/dbazure/download/insider/20d998eddb6e754209acfd380463fa0567ac93c2/code-insiders_1.151.0-1796981001_armhf.deb)
sha256sums=('bf8abef6671392bf1f11d203fd940cc44e764e9c6352be7799880535c2f15087')
sha256sums_x86_64=('a68b460ddc0b1d4d2bde7476ba217e0ef4093f2a2648d7a70a8bb97019533c32')
sha256sums_aarch64=('1bba92cc5665ebb812b5c575063e9735a8fe46b109268459f2da4aa57cbf1120')
sha256sums_armv7h=('3fd7d89f322697be3a855712ad7fbffd2cd4aa9d0fbd64bec09c9edf03bf4d37')

package() {
  bsdtar -xf data.tar.xz -C "${pkgdir}/"

  install -d "${pkgdir}/usr/bin"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"

  ln -s /usr/share/code-insiders/resources/app/LICENSE.rtf \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.rtf"

  # Launcher
  install -m755 "${srcdir}/${_pkgname}-bin.sh" "${pkgdir}/usr/bin/code-insiders"

  # Fix the desktop entries
  sed -i \
    -e 's/^\(Exec=\)[^ ]*/\1code-insiders/g' \
    "${pkgdir}"/usr/share/applications/*.desktop

  # setuid on chrome-sandbox
  # Comment out if using a kernel without user namespaces, like linux-hardened
  chmod u-s "${pkgdir}/usr/share/code-insiders/chrome-sandbox"
}
