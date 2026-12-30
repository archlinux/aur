# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: Xavion <Xavion (dot) 0 (at) Gmail (dot) com>
# Contributor: derchef <mjindra (at) derchef (dot) email>
# Contributor: Evgeniy Alekseev <arcanis at archlinux dot org>
# Contributor: Ray Rashif <schiv at archlinux dot org>
# Contributor: Brad Fanella <bradfanellaat archlinux dot us>

pkgname=eric
_name="${pkgname}_ide"
pkgver=27.1
pkgrel=1
pkgdesc="A full-featured Python editor and IDE"
arch=('any')
url="https://eric-ide.python-projects.org/"
license=('GPL-3.0-or-later')
depends=('python'
         'python-asttokens'
         'python-chardet'
         'python-coverage'
         'python-docutils'
         'python-editorconfig'
         'python-fido2'
         'python-jedi'
         'python-markdown'
         'python-packaging'
         'python-psutil'
         'python-pygments'
         'python-pyqt6'
         'python-pyusb'
         'python-qscintilla-qt6'
         'python-requests'
         'python-semver'
         'python-tomlkit'
         'python-trove-classifiers'
         'python-watchdog'
         'python-yaml'
         'qt6-serialport'
         'qt6-tools'
         'qt6-websockets')
makedepends=('mercurial' 'python-build' 'python-installer' 'python-setuptools')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name}-${pkgver}.tar.gz")
sha256sums=('08e8dc0a303eb52eb23feca71c3fc382107341a29a03e3b7c423b2ea380bf7ab')

build() {
    cd "${_name}-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_name}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
    local eric_dir="${pkgdir}/${site_packages}/eric7"
    install -Dm644 "${eric_dir}/data/linux/eric7.appdata.xml" -t "${pkgdir}/usr/share/metainfo"
    for file in eric{,MPy,Tray,Web}; do
        install -Dm644 "${eric_dir}/pixmaps/${file}48_icon.png" "${pkgdir}/usr/share/pixmaps/${file}.png"
    done
    for file in eric7_{ide,browser,mpy,tray}; do
        sed -i 's|@BINDIR@|/usr/bin|g' "${eric_dir}/data/linux/${file}.desktop"
        install -Dm644 "${eric_dir}/data/linux/${file}.desktop" -t "${pkgdir}/usr/share/applications"
    done
}
