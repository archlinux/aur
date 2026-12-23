# Maintainer: Valentin Baraise <archlinux@baraise.fr>
# Contributor: Jesus Martin Ortega Martinez (madara125) <martin.ortega.arashi@gmail.com>
# Contributor: Kevin Muñoz (MrHacker) <kmunoz@condorbs.net>
pkgname=wazuh-agent-5
pkgver=5.0.0
pkgrel=1
pkgdesc="Wazuh Agent actively protects Arch Linux systems with advanced threat prevention, detection, and response capabilities."
arch=('x86_64' 'aarch64')
url="https://wazuh.com/"
license=('gpl2')
depends=(
  'curl'
  'sudo'
  'python'
  'inetutils'
)
optdepends=(
  'lsb-release'
)

# Paquet de la branche 5.x de l'agent Wazuh. Il entre en conflit avec
# wazuh-agent (branche 4.x, mêmes fichiers sous /var/ossec) : pacman proposera
# de le remplacer lors de l'installation, ce qui gère la migration 4.x -> 5.0.
# ATTENTION : un agent 5.0 nécessite un manager Wazuh 5.0 (nouveau protocole
# HTTPS, port 1517) ; la mise à jour n'est supportée que depuis 4.14+.
conflicts=('wazuh-agent' 'wazuh-manager')

# Nom des RPM publiés par Wazuh (identique quel que soit le nom du paquet AUR)
_upkgname=wazuh-agent

# NOTE 5.0 : les dépendances 'perl', 'brotli' et 'nodejs' du paquet 4.x ont été
# retirées : aucun script ni binaire du RPM 5.0.0 ne les utilise (vérifié par
# revue des shebangs et des références dans toute l'arborescence extraite).
# 'inetutils' est conservé pour les configurations 4.x préservées lors d'une
# mise à jour (localfile "netstat listening ports").

backup=(
  "var/ossec/etc/client.keys"
  "var/ossec/etc/local_internal_options.conf"
  "var/ossec/etc/ossec.conf"
)

source=(
  "ossec.conf"
)
source_x86_64=("https://packages.wazuh.com/production/5.x/yum/${_upkgname}-${pkgver}.x86_64.rpm"
)
source_aarch64=("https://packages.wazuh.com/production/5.x/yum/${_upkgname}-${pkgver}.aarch64.rpm"
)

sha512sums=('34b325f9f9478030f1de7b5bdd0ce94a76ade0203479d36c4f640eb32b95a60dd11c14c35fa6d7eae00bcce4291890f53d2dbc8556451408b25965daa3f4f3a8')
sha512sums_x86_64=('75b7cdee0136d044cf66081119de4b2088798342c4c366fe252834409424c4086258e7b46a7270741017706392f899a6e7e25891487c334f2a1f09ee7d6a18f4')
sha512sums_aarch64=('73b5b636ad8cea6ee981f93654291823fd042401879bd2f115d20646920978437b3dca2c82902e2aa357fa61ec8fc5244949b1b8965dce41d8f6be74be7aec63')

install=$pkgname.install

prepare() {
  # Corriger les permissions restrictives du RPM pour que makepkg puisse
  # nettoyer $srcdir (même raison qu'en 4.x).
  chmod -R u+rwX "$srcdir/var/ossec"
}

package() {
  cd "$pkgdir"

  # Le RPM livre etc/rc.d/init.d/wazuh-agent (SysV) : il n'est pas embarqué,
  # Arch utilise systemd. Le postinstall du RPM officiel le supprime d'ailleurs
  # lui-même lorsque systemd est présent.
  mv "$srcdir/usr" .
  mv "$srcdir/var" .

  # S'assurer que le répertoire de configuration existe
  mkdir -p "$pkgdir/var/ossec/etc"

  # Installer ossec.conf par défaut pour Arch Linux (format 5.0 :
  # <agent><manager><endpoint> au lieu de <client><server><address>)
  install -Dm644 "$srcdir/ossec.conf" "$pkgdir/var/ossec/etc/ossec.conf"

  if [ -f "$pkgdir/var/ossec/etc/local_internal_options.conf" ]; then
    chmod 644 "$pkgdir/var/ossec/etc/local_internal_options.conf"
  fi

  # Si client.keys n'existe pas, en créer un vide avec des permissions adéquates
  if [ ! -f "$pkgdir/var/ossec/etc/client.keys" ]; then
    install -Dm644 /dev/null "$pkgdir/var/ossec/etc/client.keys"
  else
    chmod 644 "$pkgdir/var/ossec/etc/client.keys"
  fi

  # Permissions du fichier de service systemd
  chmod 644 "$pkgdir/usr/lib/systemd/system/wazuh-agent.service"
}
