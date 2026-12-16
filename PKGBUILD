# Maintainer: cam <cam@legitbiz.xyz>
pkgname=amass-wizard
pkgver=0.1.0
pkgrel=1
pkgdesc="Interactive install, credential import, and live-validation wizard for OWASP Amass v5"
arch=('any')
url="https://github.com/legitbizXYZ/amass-wizard"
license=('MIT')
depends=('amass' 'jq' 'yq')
source=("amass-wizard-0.1.0.tar.gz::https://github.com/legitbizXYZ/amass-wizard/archive/bb898b53ef4a7d1a023152205e8713b1e07a45bd.tar.gz")
sha256sums=('6640af2e89ea720c9477f53c6c00742828e8a35e99cb65b34327fb64e8190f7f')

package() {
    cd "amass-wizard-bb898b53ef4a7d1a023152205e8713b1e07a45bd"
    install -Dm0755 amass_wizard.sh "$pkgdir/usr/bin/amass-wizard"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/amass-wizard/LICENSE"
    install -Dm0644 README.md "$pkgdir/usr/share/doc/amass-wizard/README.md"
}
