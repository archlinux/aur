# Maintainer: lucas007 <lucaszhou007@163.com>
_pkgname=wechat-mp
_commit_hash='60649d0a428c301acb6981c6ce220dd5d02284a7'
pkgname=wechat-mp-git
pkgver=r2.60649d0
pkgrel=1
pkgdesc="Search, track and download WeChat Official Account articles through WeRead (read-only), with a local SQLite store"
arch=('any')
url="https://github.com/wangpfcn/wechat-mp"
license=('MIT')
depends=('nodejs>=22.14')
makedepends=('git')
source=("git+https://github.com/wangpfcn/wechat-mp.git#commit=${_commit_hash}")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname" || exit
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

package() {
  cd "$_pkgname" || exit

  # Install all runtime files into /usr/share/wechat-mp
  install -dm755 "$pkgdir/usr/share/$_pkgname"
  cp -r scripts "$pkgdir/usr/share/$_pkgname/"
  cp -r tests "$pkgdir/usr/share/$_pkgname/"
  cp package.json wxmp wxmp.cmd README.md CHANGELOG.md SKILL.md LICENSE "$pkgdir/usr/share/$_pkgname/"

  # Install license
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  # Create wrapper script that calls the installed wxmp
  install -dm755 "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/wxmp" <<'EOF'
#!/bin/sh
# Wrapper for wechat-mp: follows the symlink to find the real script in /usr/share/wechat-mp
SELF=$0
while [ -h "$SELF" ]; do
  LINK_DIR=$(CDPATH= cd -P -- "$(dirname -- "$SELF")" && pwd)
  SELF=$(readlink -- "$SELF")
  case $SELF in
    /*) ;;
    *) SELF=$LINK_DIR/$SELF ;;
  esac
done
DIR=$(CDPATH= cd -P -- "$(dirname -- "$SELF")" && pwd)
exec node --no-warnings /usr/share/wechat-mp/scripts/wxmp.mjs "$@"
EOF
  chmod 755 "$pkgdir/usr/bin/wxmp"
}
