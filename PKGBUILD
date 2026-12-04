# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>

pkgname=shellcheck-bin-doc
pkgdesc='Man pages for shellcheck-bin'
pkgver=0.12.0
pkgrel=1
url='https://shellcheck.net'
arch=(any)
license=('GPL-3.0-or-later')
makedepends=('pandoc')
source=("shellcheck-${pkgver}.1.md::https://raw.githubusercontent.com/koalaman/shellcheck/v${pkgver}/shellcheck.1.md"
        "${pkgname}-${pkgver}::https://raw.githubusercontent.com/koalaman/shellcheck/v${pkgver}/manpage")
b2sums=('797964733c035bd144e0203f53de53152d62e95f2d4eebaba5be6131f3c849bfea5dbbf08001ecf1e110f641ad38bf905904a5c4b86376a14296485b7ff3b830'
        'b52b528495a4be379cdfe226a3a1118e26f5faf71651464854d28ca1aee981a594e729acf9243f9de5574fa388778e4b180297f70349043453447f9fab383d70')

build() {
  ln -v -s "shellcheck-${pkgver}.1.md" -f shellcheck.1.md
  sh "${pkgname}-${pkgver}"
}

package() {
  depends=('shellcheck-bin')

  install -vD -t "${pkgdir}/usr/share/man/man1/" -m644 shellcheck.1
}
