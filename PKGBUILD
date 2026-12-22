# Maintainer: sphekes <sphekes@qq.com>

pkgname=voyager-cli
pkgver=0.5.2
pkgrel=1
pkgdesc='Ask ChatGPT from your terminal or coding agent through the Voyager browser extension'
arch=('any')
url='https://github.com/voyager-crew/voyager-cli'
license=('MIT')
depends=('nodejs>=20.3')
optdepends=('rclone: upload attachments with --drive')
# aur/voyager and aur/voyager-bin (Lemmy/PieFed client) also install /usr/bin/voyager.
conflicts=('voyager')
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/@voyager-crew/cli/-/cli-$pkgver.tgz")
sha256sums=('b9353bbdd5b411e674c0a89745da5a4513a16bc335df6650b278fe45507afbef')

check() {
  local version
  version="$(VOYAGER_HOME="$srcdir/check-home" node package/dist/cli.mjs --version)"
  [[ "$version" == "$pkgver" ]]
  VOYAGER_HOME="$srcdir/check-home" node package/dist/cli.mjs --help >/dev/null
}

package() {
  cd package

  install -Dm755 dist/cli.mjs "$pkgdir/usr/lib/$pkgname/cli.mjs"
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/cli.mjs" "$pkgdir/usr/bin/voyager"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md README_ZH.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 skills/voyager/SKILL.md "$pkgdir/usr/share/doc/$pkgname/skills/voyager/SKILL.md"
}
