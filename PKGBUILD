# Maintainer: AlphaJack <alphajack at tuta dot io>
# Maintainer: Vladislav Minakov <v at minakov dot pro>
# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname="modsecurity-crs"
pkgver=4.32.0
pkgrel=2
pkgdesc="OWASP ModSecurity Core Rule Set"
_modsecver=3.0.19
url="https://github.com/coreruleset/coreruleset"
license=(Apache-2.0)
arch=(any)
depends=(libmodsecurity)
optdepends=('geoip-database: for country-based rules'
  'nginx: HTTP server'
  'angie: HTTP server'
  'apache: HTTP server'
  'bash: regex-assembly for REQUEST-932-APPLICATION-ATTACK-RCE')
source=("coreruleset-$pkgver.tar.gz::https://github.com/coreruleset/coreruleset/archive/refs/tags/v$pkgver.tar.gz"
  "https://github.com/coreruleset/coreruleset/releases/download/v$pkgver/coreruleset-$pkgver.tar.gz.asc"
  "modsecurity-$_modsecver.conf-recommended::https://raw.githubusercontent.com/owasp-modsecurity/ModSecurity/v$_modsecver/modsecurity.conf-recommended"
  "unicode-$_modsecver.mapping::https://raw.githubusercontent.com/owasp-modsecurity/ModSecurity/v$_modsecver/unicode.mapping"
  modsecurity-crs.hook
  modsecurity-crs-reload.sh)
sha512sums=('8c19412889b8b8bd9496efe72fbb7ddd3f7d5c2a2f19ec5d89c973defbfabad070f44189e567ffb7a6f3fe5d03f06c54b3fa31bb54d28883fbb64e215daf5e59'
  'SKIP'
  'dfed3a3fcc0e62ca38862476465b8c52424ca60ed83be666577aa454772423e685efcfed06df88238342322018f141229eba0e18752a826b63e7d0144eeb86a1'
  'da4a211a1791e4fc68b7cf18917c892d72fd6e1c22b312a21ae21ff8fba25365a9efeee4a9a00352ada25b3b0f6226e844f7f9bbedbcb7ab6424349841c3d42e'
  '94eaf31a72f517a02d9743edd159dd86309cfd7ed5bb5c8ca023ee74d93689212a66ab064c404192a6ec4dcc133fe321b0ab59e068c6d28ba275401e187c5ac3'
  'c4d0b5cca431b43ccae11d6272c040869b995f15b01412cdec754450f05f4063e939fa499d518735eab7905c4106a4a1c1e168da2c741b3d4a6d8a238c5923c0')
b2sums=('4a610505c6df0a0a6bb6489bb1f9c48f5f14e646598883f45b93727cb81673b0459f8952bd3bff6c223a8dc4ce2181563a0c17a525a0af3bde6dd5aac3f2fda4'
  'SKIP'
  '16999fec544f3b50965b2c71a596bcf863bf47a026cd0d5dcd924f07780662fee5fe7fb00193a9d7c16dc884f62f35c233472bf0ce23eb38382a1be80358949a'
  '81760f570952b472dcdd3a5b5a2214136e21d1a1cdf65b6d16c615ef4ac6df056b37eebe9ce1f175aa72c664fa7405b1e6edc57847e64511cc64d969ad4490e7'
  '9aa170c863780a2a58c9892102ba296065b1e217dbf78cec7c4dc34a2f22f8931e7c68d0e9613ab53e8edf7cf0b98d25a2d88c3bcbe41c69e9d19e9df4ce845d'
  '5c1eb3987fdb83c7b51bd599309a04d3a204b031cdd0747a71d9c1fbdc4facb7baaf16c17446895a9e9dd198f81208d16abdb247423e23ccde557807ee3a645f')
# See https://coreruleset.org/docs/1-getting-started/1-1-crs-installation/#verifying-releases
validpgpkeys=(36006F0E0BA167832158821138EEACA1AB8A6E72)
backup=(etc/modsecurity/modsecurity.conf
  etc/modsecurity/crs/crs-setup.conf
  etc/modsecurity/crs/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
  etc/modsecurity/crs/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf)
options=(!strip !debug)
install="modsecurity-crs.install"

prepare() {
  # activate response, disable audit log, disable telemetry
  sed "$srcdir/modsecurity-$_modsecver.conf-recommended" \
    -e "s|SecRuleEngine DetectionOnly|#&\nSecRuleEngine On|" \
    -e "s|SecAuditEngine RelevantOnly|#&\nSecAuditEngine Off|" \
    -e "s|SecStatusEngine On|#&\nSecStatusEngine Off|" \
    >"$srcdir/modsecurity.conf"

  echo "
Include /etc/modsecurity/crs/crs-setup.conf
Include /usr/share/modsecurity/crs/plugins/*-config.conf
Include /etc/modsecurity/crs/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf
Include /usr/share/modsecurity/crs/rules/*.conf
Include /etc/modsecurity/crs/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf" >>"$srcdir/modsecurity.conf"
}

package() {
  cd "coreruleset-$pkgver" || exit

  # custom configurations
  # https://coreruleset.org/docs/deployment/quick_start/#setting-up-the-main-configuration-file
  install -D -m 644 "$srcdir/modsecurity.conf" "$pkgdir/etc/modsecurity/modsecurity.conf"
  install -D -m 644 "$srcdir/unicode-$_modsecver.mapping" "$pkgdir/etc/modsecurity/unicode.mapping"
  install -D -m 644 "crs-setup.conf.example" "$pkgdir/etc/modsecurity/crs/crs-setup.conf"
  install -D -m 644 "rules/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf.example" "$pkgdir/etc/modsecurity/crs/REQUEST-900-EXCLUSION-RULES-BEFORE-CRS.conf"
  install -D -m 644 "rules/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf.example" "$pkgdir/etc/modsecurity/crs/RESPONSE-999-EXCLUSION-RULES-AFTER-CRS.conf"

  # community rules
  install -d "$pkgdir/usr/share/modsecurity/crs"
  cp -R "rules" "$pkgdir/usr/share/modsecurity/crs"
  rm "$pkgdir"/usr/share/modsecurity/crs/rules/*.conf.example
  cp -R "regex-assembly" "$pkgdir/usr/share/modsecurity/crs"
  cp -R "plugins" "$pkgdir/usr/share/modsecurity/crs"

  # The web servers that use them read them again after an upgrade
  install -Dm644 "$srcdir/modsecurity-crs.hook" -t "$pkgdir/usr/share/libalpm/hooks"
  install -Dm755 "$srcdir/modsecurity-crs-reload.sh" "$pkgdir/usr/share/libalpm/scripts/modsecurity-crs-reload"
}
