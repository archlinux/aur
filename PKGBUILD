# Maintainer: Peter Mattern <pmattern at arcor dot de>

pkgname=thunderbird-extension-cardbook
pkgver=121.6
_commit=f41f8c7be838aa1b6c43a8eaf4432d2de79df333
pkgrel=1
pkgdesc='A new Thunderbird address book based on the CardDAV and vCard standards'
arch=('any')
url='https://gitlab.com/cardbook/cardbook'
license=('MPL-2.0')
depends=('thunderbird')
conflicts=('thunderbird<128' 'thunderbird>=165')
source=("${url}/-/archive/${_commit}/${pkgname#thunderbird-extension-}-${pkgver}.tar.gz")
sha256sums=('92fbd30c8ab2ef897a60443ce86dfa56148a549a5b5e692fc78dc93a78dcda7d')

build() {
    cd CardBook-${_commit}
    export _archivefilename=$(grep '"id"' manifest.json | awk -F \" '{print $4}')
    bsdtar -caf "${srcdir}"/${_archivefilename}.zip chrome experiments _locales background.html background.js LICENSE manifest.json policy.md README.md
}

package() {
    install -D -m644 ${_archivefilename}.zip "${pkgdir}"/usr/lib/thunderbird/extensions/${_archivefilename}.xpi
}
