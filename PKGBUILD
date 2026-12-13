# Maintainer: BrainwreckedTech <bwt at bwt dot com dot de>
# Contributor: maximalist <maximl1st at gmail dot com>

pkgname=cockpit-zfs-manager-fonts
pkgver=1
pkgrel=1
pkgdesc="Restore the fonts cockpit-zfs-manager uses but cockpit itself dropped as of 277-1."
arch=('any')
url="https://github.com/45Drives/cockpit-zfs-manager/issue/15"
license=('LGPL-3.0-or-later')
depends=('cockpit')

_fonturl='https://scripts.45drives.com/cockpit_font_fix/fonts'

source=("${_fonturl}/fontawesome.woff"
  "${_fonturl}/glyphicons.woff"
  "${_fonturl}/patternfly.woff"
  "${_fonturl}/OpenSans-Semibold-webfont.woff")

sha256sums=('ba0c59deb5450f5cb41b3f93609ee2d0d995415877ddfa223e8a8a7533474f07'
            'a26394f7ede100ca118eff2eda08596275a9839b959c226e15439557a5a80742'
            'f4999ea5946bdc04c761b4c0a69629ca36ce303b9ce757ab65e6588264baeca2'
            'ab823b2f6201651b4f8d0fc7afa16f0808ff92a96bd5a73273239151bf0e10d0')

package() {
  install -Dm644 "$srcdir/fontawesome.woff" "$pkgdir/usr/share/cockpit/base1/fonts/fontawesome.woff"
  install -Dm644 "$srcdir/glyphicons.woff" "$pkgdir/usr/share/cockpit/base1/fonts/glyphicons.woff"
  install -Dm644 "$srcdir/patternfly.woff" "$pkgdir/usr/share/cockpit/base1/fonts/patternfly.woff"
  install -Dm644 "$srcdir/OpenSans-Semibold-webfont.woff" "$pkgdir/usr/share/cockpit/static/fonts/OpenSans-Semibold-webfont.woff"
}
