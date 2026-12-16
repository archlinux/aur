# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: Audun-Marius Gangstø <audun@gangsto.org>

pkgname=lsi-sas2ircu
pkgver=20.00.00.00
pkgrel=12
pkgdesc="LSI cfggen utility for 2004/2008 chipset based Avago / LSI Fusion MPT2 SAS devices."
url="https://www.broadcom.com/support/download-search?pg=Storage+Adapters,+Controllers,+and+ICs&pf=SAS/SATA+Host+Bus+Adapters"
# statically linked i386 binary, runs on x86_64 without lib32 dependencies
arch=('x86_64')
license=('LicenseRef-Broadcom-proprietary')
source=("https://docs.broadcom.com/docs-and-downloads/host-bus-adapters/host-bus-adapters-common-files/sas_sata_6g_p20/SAS2IRCU_P20.zip"
        'LICENSE')
sha256sums=('cfcd37dcdb0ccd86d5546e1945e40cfcd11ba8fdaaeee94521a03855f448f35d'
            'cbeb32207ebf7e37548b990766f43dcc977dbff03626d487f653b97d81e37bbf')

package() {
	install -Dm755 SAS2IRCU_P20/sas2ircu_linux_x86_rel/sas2ircu "$pkgdir/usr/bin/sas2ircu"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
