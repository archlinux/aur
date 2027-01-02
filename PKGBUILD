# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
# Contributor: Aikawa Yataro <aikawayataro at protonmail dot com>
# Contributor: Tricia, `creyon` <gtcreyon@gmail.com>
# Contributor: xiliuya <xiliuya@aliyun.com>
# Contributor: Alexandre `Zopieux` Macabies <web+aur@zopieux.com>

pkgname=ffdec-git
pkgver=26.7.0.r9723.96152c3
pkgrel=1
pkgdesc="Open Source Flash SWF decompiler and editor, git version"
arch=('any')
url="https://github.com/jindrapetrik/jpexs-decompiler"
license=('GPL-3.0-or-later')
provides=("ffdec=$pkgver")
conflicts=('ffdec')
depends=(
  'java-runtime>=8'
  'bash'
  'hicolor-icon-theme'
)
makedepends=(
  'ant'
  'java-environment>=8'
  'git'
)
source=(
  "ffdec::git+$url#branch=dev"
  'ffdec.desktop'
)
b2sums=(
  'SKIP'
  '8219c7198174dfd0ee66904a40cd448d43389dde9310e018d07a919590b603579bc8a0baf19361111a29706289f5f51939897a3ef60295ba5c4a7dc656133723'
)

pkgver() {
  cd ffdec
  local _tag="$(git tag --list 'version*' | sort -V | tail -1 | sed 's/^version//')"
  printf "%s.r%s.g%s" "$_tag" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd ffdec
  IFS='.' read -r major minor release revision commit <<< "$pkgver"
  sed -E -i -e 's/(name="version.major" value=")0(")/\1'"$major"'\2/g'       build.xml
  sed -E -i -e 's/(name="version.minor" value=")0(")/\1'"$minor"'\2/g'       build.xml
  sed -E -i -e 's/(name="version.release" value=")0(")/\1'"$release"'\2/g'   build.xml
  sed -E -i -e 's/(name="version.debug" value=")true(")/\1false\2/g'         build.xml
  ant build
}

check() {
  cd ffdec
  ant test
}

package() {
  install -Dm0644 ffdec.desktop -t "$pkgdir/usr/share/applications"
  
  cd ffdec

  install -Dm0644 dist/*.jar -t "$pkgdir/usr/share/java/ffdec"
  install -Dm0644 lib/*.jar -t "$pkgdir/usr/share/java/ffdec/lib"

  install -Dm0755 dist/ffdec.sh "$pkgdir/usr/bin/ffdec"

  install -Dm0644 resources/common/icon.png "$pkgdir/usr/share/pixmaps/ffdec.png"
  install -Dm0644 resources/common/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/ffdec.png"

  install -Dm0644 license.txt lib/*.license.txt lib/*.license -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm0644 resources/common/com.jpexs.decompiler.flash.metainfo.xml -t "$pkgdir/usr/share/metainfo"
}

# vim: ts=2 sw=2 et:
