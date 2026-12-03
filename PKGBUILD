# Maintainer: azzuriel <azzuriel@antarien.com>
pkgname=ase-explorer
# epoch, weil die veroeffentlichte 00.00.35 nie aus der SSOT stammte: die Wurzel-VERSION zaehlt
# Commits OHNE die reinen VERSION-Schriebe (update_version_from_git.sh:173,
# `rev-list --count HEAD -- . ':(exclude)VERSION'`) und steht deshalb heute bei 00.00.29. Ohne
# epoch waere jede Angleichung an die SSOT ein Downgrade und pacman bote sie nie an
# (`vercmp 00.00.29-1 00.00.35-1` = -1). Mit epoch gilt wieder die SSOT allein
# (`vercmp 1:00.00.29-1 00.00.35-1` = 1) — ab hier laufen Paket und Katalog gleich.
epoch=1
# 00.00.43 ist der Stand der VERSION-SSOT (ASE_CLIENT_EXPLORER) am 2026-12-03 und traegt die
# SHA-Header aus dem SHA-Bau desselben Tages (siehe die vier Header in source=). DIE QUELLEN
# KOMMEN VON HEAD, nicht von einem Tag — deshalb ist die Version die EINZIGE Stelle, die ueber
# das Anbieten entscheidet.
pkgver=00.00.43
pkgrel=1
pkgdesc='ASE Hierarchical Project Explorer with NerdFont Icons'
arch=('x86_64')
url='https://github.com/antarien/ase-client-explorer'
license=('custom')
# spdlog UND entt stehen hier NICHT, obwohl ase::log beide braucht: der Client baut sie aus
# der Quelle und bindet sie statisch, so wie alle fuenf Tiers. Das Repo-Paket spdlog waere
# eine Shared Library und zoege libfmt nach — gemessen scheitert genau das, wenn ein zweites
# Praefix im Suchpfad eine aeltere libfmt fuehrt. Statisch gebunden braucht die Laufzeit nichts.
depends=('gtkmm-4.0' 'libadwaita' 'ttf-fira-code' 'ttf-nerd-fonts-symbols-mono' 'nlohmann-json' 'libgit2')
makedepends=('cmake' 'ninja' 'gcc' 'pkgconf' 'git')
source=(
    "ase-client-explorer::git+https://github.com/antarien/ase-client-explorer.git"
    "ase-utils::git+https://github.com/antarien/ase-utils.git"
    "ase-fileio::git+https://github.com/antarien/ase-fileio.git"
    "ase-json::git+https://github.com/antarien/ase-json.git"
    "ase-adp-gtk::git+https://github.com/antarien/ase-adp-gtk.git"
    "ase-adp-libgit2::git+https://github.com/antarien/ase-adp-libgit2.git"
    "ase-adp-libcuckoo::git+https://github.com/antarien/ase-adp-libcuckoo.git"
    # DIE LISTE IST DER TRANSITIVE ABSCHLUSS, NICHT DIE BINDELISTE DES ZIELS.
    #
    # ase-containers und ase-math zieht die CMakeLists des Explorers selbst (:62, :67),
    # ase-types der Adapter ase-adp-libgit2 (:130) hinter `if(NOT TARGET ase::types)`. Alle drei
    # fehlten hier, und der Bau brach in der Konfigurationsphase ab: `add_subdirectory given
    # source … which is not an existing directory`.
    #
    # Wer die Liste aus `target_link_libraries` ableitet, bekommt genau diese Luecke: gebunden
    # wird gegen ZIELE, geholt werden VERZEICHNISSE. Auf einer Entwicklermaschine faellt das nie
    # auf, weil das Monorepo vollstaendig daliegt — der Fremdbau ist die erste Messung.
    #
    # core/ase-log GEHOERT SEIT 2026-10-05 DAZU, und hier stand das Gegenteil: „NICHT gebraucht
    # […] der Zug steht hinter `if(CMAKE_SOURCE_DIR STREQUAL CMAKE_CURRENT_SOURCE_DIR)` und gilt
    # ihrem eigenen Beispiel-Executable". Das war richtig gemessen, SOLANGE allein die beiden
    # Adapter es nannten. Der Explorer zieht es jetzt selbst, weil er bis dahin keinen
    # Fehlerkanal hatte und ein fehlgeschlagener Dateistart nirgends sichtbar war.
    #
    # ase-ecs und entt kommen mit, nicht als Wahl: ase::log → ase::ecs → entt, ase::types.
    # entt steht in keinem Arch-Repo, also wird es als Quelle geholt und unten ueber
    # FETCHCONTENT_SOURCE_DIR_ENTT eingehaengt — damit klont der Bau nichts selbst.
    #
    # ALLE QUELLEN SIND ANONYM ERREICHBAR, gemessen ohne Zugangsdaten mit ase-utils als
    # Positivkontrolle. ase-platform, ase-log und ase-ecs waren bis zu diesem Stand privat und
    # liessen den Fremdbau am Holen scheitern; sie sind es nicht mehr. Dieselbe Lage hatten
    # ase-containers, ase-math und ase-types am 2026-09-16.
    #
    # DIE LISTE WIRD NIE AUF DIE VORHANDENE SICHTBARKEIT ZURECHTGESCHNITTEN. Wer das tut,
    # baut ein Paket, das allein auf der Maschine des Autors uebersetzt — und merkt es nicht,
    # weil dort das ganze Monorepo liegt. Der Abschluss bestimmt die Sichtbarkeit, nicht
    # umgekehrt; ein Vorhaben, das ueber das AUR an die Linux-Gemeinschaft geht, kann keine
    # private Kante im Abschluss tragen.
    #
    # DER ABSCHLUSS BESTIMMT DIE SICHTBARKEIT, NICHT UMGEKEHRT.
    #
    # Die drei waren bis 2026-09-16 privat und der Fremdbau scheiterte am Holen
    # (`could not read Username`). Sie sind jetzt oeffentlich — anonym ueber https geprueft,
    # zusammen mit ase-utils als Positivkontrolle. Wer hier stattdessen den Abschluss
    # zurechtschneidet, bis er in die vorhandene Sichtbarkeit passt, baut ein Paket, das nur
    # auf der Maschine des Autors funktioniert.
    #
    # WANN ES BRACH: der Explorer zieht ase-containers und ase-math seit 2026-06-08,
    # ase-adp-libgit2 sein ase-types seit 2026-09-08. Das zuletzt veroeffentlichte 00.00.35
    # stammt vom 2026-05-13 — seither hat niemand neu uebersetzt, und deshalb hat niemand
    # gemerkt, dass der Abschluss ueber den oeffentlichen Rand gewachsen war.
    "ase-containers::git+https://github.com/antarien/ase-containers.git"
    "ase-math::git+https://github.com/antarien/ase-math.git"
    "ase-types::git+https://github.com/antarien/ase-types.git"
    "ase-log::git+https://github.com/antarien/ase-log.git"
    "ase-ecs::git+https://github.com/antarien/ase-ecs.git"
    # ase-platform steht in KEINER dokumentierten Kette und brach den Bau trotzdem:
    # core/ase-ecs/CMakeLists.txt:188 bindet es als PRIVATE fuer sleep_nanos(). Ein
    # PRIVATE-Eintrag wird nicht weitergereicht, muss aber im Baum stehen. Gefunden hat es
    # erst eine Rechnung ueber die CMakeLists statt ueber ihre Beschreibung.
    "ase-platform::git+https://github.com/antarien/ase-platform.git"
    # Die Tags sind festgenagelt, weil cmake/Dependencies.cmake und die CMakeLists des
    # Explorers dieselben Fassungen deklarieren: ein wanderndes HEAD waere ein zweiter Stand
    # im selben Baum.
    "entt::git+https://github.com/skypjack/entt.git#tag=v3.13.0"
    "spdlog::git+https://github.com/gabime/spdlog.git#tag=v1.13.0"
    # SHA-AUSLIEFERUNG: die vier Header sind Kopien aus sha-web-console/generated, Stand
    # origin/main. SHA ist die SSOT, jedes Projekt traegt seine Kopie selbst — sie werden mit
    # jeder SHA-Aenderung hier neu eingesetzt, Name UND Inhalt, danach updpkgsums.
    # Bis 2026-11-18 lagen hier die Kopien vom 2026-04-20: f353b21 (2026-10-20) zog den Include
    # im Explorer auf file_icons.hpp nach, die Kopie hiess weiter file-icons.hpp, und jeder Bau
    # ab HEAD brach mit `file_icons.hpp: Datei oder Verzeichnis nicht gefunden`.
    "file_icons.hpp"
    "colors.hpp"
    "design_tokens.hpp"
    "ui_icons.hpp"
)
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            '8fac6707a0097a250d7778bf50c6bf04ce2b9b5e187a08bf2c07bc62093f8253'
            'd12d1668461358c6d82560b3d90687a76482e3fa4419bb5ceea9ff54f657326f'
            'c74a70394cc1bc90fcd253a4c79bae8d4d1d4219576b796f270c88dbad3c1f07'
            'd601125cfa047ff3020656f5751ca0b3a54752f2597b3ba310dc9055fa01bdaa')

prepare() {
    # Reconstruct monorepo layout expected by CMakeLists.txt
    # (../../foundation, ../../adapter, ../sha-client-web)
    cd "${srcdir}"
    mkdir -p ase-root/foundation ase-root/adapter ase-root/core ase-root/clients \
             ase-root/clients/sha-client-web/sha-web-console/generated
    mv ase-utils            ase-root/foundation/
    mv ase-fileio           ase-root/foundation/
    mv ase-json             ase-root/foundation/
    mv ase-containers       ase-root/foundation/
    mv ase-math             ase-root/foundation/
    mv ase-types            ase-root/foundation/
    mv ase-platform         ase-root/foundation/
    mv ase-log              ase-root/core/
    mv ase-ecs              ase-root/core/
    mv ase-adp-gtk          ase-root/adapter/
    mv ase-adp-libgit2      ase-root/adapter/
    mv ase-adp-libcuckoo    ase-root/adapter/
    mv ase-client-explorer  ase-root/clients/
    install -m644 -t ase-root/clients/sha-client-web/sha-web-console/generated/ \
        "${srcdir}/file_icons.hpp" \
        "${srcdir}/colors.hpp" \
        "${srcdir}/design_tokens.hpp" \
        "${srcdir}/ui_icons.hpp"
}

build() {
    cd "${srcdir}/ase-root/clients/ase-client-explorer"
    # Die beiden FETCHCONTENT_SOURCE_DIR_* zeigen auf die oben GEHOLTEN Quellen. Ohne sie
    # klonte FetchContent in der CMakeLists des Explorers waehrend build(), und ein Paketbau,
    # der selbst ins Netz greift, ist weder nachvollziehbar noch offline wiederholbar.
    cmake -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DFETCHCONTENT_SOURCE_DIR_ENTT="${srcdir}/entt" \
        -DFETCHCONTENT_SOURCE_DIR_SPDLOG="${srcdir}/spdlog"
    ninja -C build
}

package() {
    cd "${srcdir}/ase-root/clients/ase-client-explorer"
    DESTDIR="${pkgdir}" ninja -C build install
    install -Dm644 packaging/ase-explorer.desktop \
        "${pkgdir}/usr/share/applications/ase-explorer.desktop"

    # Brand icons (committed in tool repo's packaging/icons/, sourced from
    # sha-web-resources/generated/ase/ via build.sh on dev machines)
    for size in 16 32 48 192 512; do
        install -Dm644 "packaging/icons/icon-${size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/ase-explorer.png"
    done
}
