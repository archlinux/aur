# Maintainer: Koen Hendriks <info@koenhendriks.nl>
#
# Installs the prebuilt binary of a GitHub release. The release workflow pins pkgver and the checksum with
# tools/aur.sh and publishes the result to the AUR.

pkgname=kanso-tui-bin
pkgver=0.12.0
pkgrel=1
pkgdesc='Terminal cockpit for Jira, GitLab merge requests and Claude Code'
arch=('x86_64')
url='https://github.com/koenhendriks/kanso'
license=('MIT')
depends=('dbus' 'gcc-libs' 'glibc')
optdepends=(
  'claude-code: start Claude Code sessions for tickets and merge requests'
  'tmux: open Claude in a tmux window or split'
  'gnome-keyring: keep tokens in the system keyring'
)
provides=('kanso-tui')
conflicts=('kanso-tui')
# The release binary is already stripped and carries no debug info.
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/kanso-$pkgver-x86_64-linux.tar.gz")
sha256sums=('d8917ea30f469291ca6a3fee8b237ea3457c684d4903f7d34482e497b40645c4')

package() {
  cd "kanso-$pkgver-x86_64-linux"
  install -Dm755 kanso "$pkgdir/usr/bin/kanso"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/kanso/"
}
