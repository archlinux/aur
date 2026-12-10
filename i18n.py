# SPDX-License-Identifier: MIT
# XMG Control Center - translations: English, Deutsch, Română, Русский, Español, Français.
# install(namespace) makes the Qt widgets of the app translate their texts by themselves
# (constructors and setText / setToolTip / setTitle ...): the code keeps English text.
# Texts built with % formatting are recognised by their pattern ("Profile: %s").
import locale
import os
import re

LANGUAGES = [("en", "English"), ("de", "Deutsch"), ("ro", "Română"), ("ru", "Русский"),
             ("es", "Español"), ("fr", "Français")]
ORDER = ("de", "ro", "ru", "es", "fr")

# English: (Deutsch, Română, Русский, Español, Français)
T = {
    # ---- main window, navigation, service banner, status ----
    "XMG Control Center": ("XMG Control Center", "XMG Control Center", "XMG Control Center", "XMG Control Center", "XMG Control Center"),
    "Control Center": ("Kontrollzentrum", "Centru de control", "Центр управления", "Centro de control", "Centre de contrôle"),
    "Laptop": ("Laptop", "Laptop", "Ноутбук", "Portátil", "Ordinateur portable"),
    "Language": ("Sprache", "Limbă", "Язык", "Idioma", "Langue"),
    "Dashboard": ("Übersicht", "Panou principal", "Обзор", "Panel", "Tableau de bord"),
    "Power and CPU": ("Energie und CPU", "Energie și CPU", "Питание и ЦП", "Energía y CPU", "Énergie et CPU"),
    "Fans": ("Lüfter", "Ventilatoare", "Вентиляторы", "Ventiladores", "Ventilateurs"),
    "Keyboard": ("Tastatur", "Tastatură", "Клавиатура", "Teclado", "Clavier"),
    "Battery": ("Akku", "Baterie", "Батарея", "Batería", "Batterie"),
    "Wireless": ("Drahtlos", "Wireless", "Беспроводная связь", "Inalámbrico", "Sans fil"),
    "Camera": ("Kamera", "Cameră", "Камера", "Cámara", "Caméra"),
    "Linux integration": ("Linux-Integration", "Integrare Linux", "Интеграция с Linux", "Integración con Linux", "Intégration Linux"),
    "BIOS and drivers": ("BIOS und Treiber", "BIOS și drivere", "BIOS и драйверы", "BIOS y controladores", "BIOS et pilotes"),
    "Open log": ("Protokoll öffnen", "Deschide jurnalul", "Открыть журнал", "Abrir registro", "Ouvrir le journal"),
    "Start and enable at boot": ("Starten und beim Booten aktivieren", "Pornește și activează la boot", "Запустить и включить при загрузке", "Iniciar y activar al arrancar", "Démarrer et activer au démarrage"),
    "Why?": ("Warum?", "De ce?", "Почему?", "¿Por qué?", "Pourquoi ?"),
    "Ready": ("Bereit", "Gata", "Готово", "Listo", "Prêt"),
    "has failed": ("ist fehlgeschlagen", "a eșuat", "завершилась с ошибкой", "ha fallado", "a échoué"),
    "is not running": ("läuft nicht", "nu rulează", "не запущена", "no está en ejecución", "ne tourne pas"),
    "keeps restarting": ("startet ständig neu", "repornește continuu", "постоянно перезапускается", "se reinicia continuamente", "redémarre sans cesse"),
    "is not running and is not enabled at boot": ("läuft nicht und ist beim Booten nicht aktiviert", "nu rulează și nu este activat la boot", "не запущена и не включена при загрузке", "no está en ejecución y no está activado al arrancar", "ne tourne pas et n'est pas activé au démarrage"),
    "has failed and is not enabled at boot": ("ist fehlgeschlagen und beim Booten nicht aktiviert", "a eșuat și nu este activat la boot", "завершилась с ошибкой и не включена при загрузке", "ha fallado y no está activado al arrancar", "a échoué et n'est pas activé au démarrage"),
    "keeps restarting and is not enabled at boot": ("startet ständig neu und ist beim Booten nicht aktiviert", "repornește continuu și nu este activat la boot", "постоянно перезапускается и не включена при загрузке", "se reinicia continuamente y no está activado al arrancar", "redémarre sans cesse et n'est pas activé au démarrage"),
    "%s rpm": ("%s U/min", "%s rpm", "%s об/мин", "%s rpm", "%s tr/min"),
    " and is not enabled at boot": (" und ist beim Booten nicht aktiviert", " și nu este activat la boot", " и не включена при загрузке", " y no está activado al arrancar", " et n'est pas activé au démarrage"),
    "The background service (xmg-ccd) %s%s. Animated keyboard effects, fan curves and restoring your settings at boot need it.":
        ("Der Hintergrunddienst (xmg-ccd) %s%s. Animierte Tastatureffekte, Lüfterkurven und das Wiederherstellen Ihrer Einstellungen beim Booten brauchen ihn.",
         "Serviciul de fundal (xmg-ccd) %s%s. Efectele animate ale tastaturii, curbele ventilatoarelor și restaurarea setărilor la boot au nevoie de el.",
         "Фоновая служба (xmg-ccd) %s%s. Она нужна для анимаций клавиатуры, кривых вентиляторов и восстановления настроек при загрузке.",
         "El servicio en segundo plano (xmg-ccd) %s%s. Lo necesitan los efectos animados del teclado, las curvas de ventilador y restaurar tus ajustes al arrancar.",
         "Le service d'arrière-plan (xmg-ccd) %s%s. Les effets animés du clavier, les courbes de ventilation et la restauration de vos réglages au démarrage en ont besoin."),
    "Service started and enabled at boot": ("Dienst gestartet und beim Booten aktiviert", "Serviciu pornit și activat la boot", "Служба запущена и включена при загрузке", "Servicio iniciado y activado al arrancar", "Service démarré et activé au démarrage"),
    "Service stopped and disabled": ("Dienst gestoppt und deaktiviert", "Serviciu oprit și dezactivat", "Служба остановлена и отключена", "Servicio detenido y desactivado", "Service arrêté et désactivé"),
    "Service restarted": ("Dienst neu gestartet", "Serviciu repornit", "Служба перезапущена", "Servicio reiniciado", "Service redémarré"),
    "Service starts at boot": ("Dienst startet beim Booten", "Serviciul pornește la boot", "Служба запускается при загрузке", "El servicio se inicia al arrancar", "Le service démarre au démarrage"),
    "Service no longer starts at boot": ("Dienst startet nicht mehr beim Booten", "Serviciul nu mai pornește la boot", "Служба больше не запускается при загрузке", "El servicio ya no se inicia al arrancar", "Le service ne démarre plus au démarrage"),
    "Service started": ("Dienst gestartet", "Serviciu pornit", "Служба запущена", "Servicio iniciado", "Service démarré"),
    "pkexec (polkit) is missing": ("pkexec (polkit) fehlt", "pkexec (polkit) lipsește", "pkexec (polkit) отсутствует", "falta pkexec (polkit)", "pkexec (polkit) est absent"),
    "Done": ("Erledigt", "Gata", "Готово", "Hecho", "Terminé"),
    "Cancelled": ("Abgebrochen", "Anulat", "Отменено", "Cancelado", "Annulé"),
    "Not authorized (no polkit agent running?)": ("Nicht berechtigt (läuft kein Polkit-Agent?)", "Neautorizat (nu rulează niciun agent polkit?)", "Нет прав (не запущен агент polkit?)", "No autorizado (¿no hay un agente de polkit en ejecución?)", "Non autorisé (aucun agent polkit actif ?)"),
    "failed (%d)": ("fehlgeschlagen (%d)", "eșuat (%d)", "ошибка (%d)", "falló (%d)", "échec (%d)"),
    "Language: %s - restarting": ("Sprache: %s – Neustart", "Limbă: %s – repornire", "Язык: %s – перезапуск", "Idioma: %s – reiniciando", "Langue : %s – redémarrage"),
    "on": ("an", "pornit", "вкл.", "activado", "activé"),
    "off": ("aus", "oprit", "выкл.", "desactivado", "désactivé"),
    # ---- dashboard ----
    "CPU load": ("CPU-Last", "Încărcare CPU", "Загрузка ЦП", "Carga de CPU", "Charge CPU"),
    "Memory": ("Arbeitsspeicher", "Memorie", "Память", "Memoria", "Mémoire"),
    "CPU fan": ("CPU-Lüfter", "Ventilator CPU", "Вентилятор ЦП", "Ventilador de CPU", "Ventilateur CPU"),
    "GPU fan": ("GPU-Lüfter", "Ventilator GPU", "Вентилятор ГП", "Ventilador de GPU", "Ventilateur GPU"),
    "Load and temperature, last 3 minutes": ("Last und Temperatur, letzte 3 Minuten", "Încărcare și temperatură, ultimele 3 minute", "Нагрузка и температура за 3 минуты", "Carga y temperatura, últimos 3 minutos", "Charge et température, 3 dernières minutes"),
    "CPU load %": ("CPU-Last %", "Încărcare CPU %", "Загрузка ЦП %", "Carga de CPU %", "Charge CPU %"),
    "CPU °C": ("CPU °C", "CPU °C", "ЦП °C", "CPU °C", "CPU °C"),
    "Power": ("Energie", "Energie", "Питание", "Energía", "Énergie"),
    "Profile: %s": ("Profil: %s", "Profil: %s", "Профиль: %s", "Perfil: %s", "Profil : %s"),
    "Silent": ("Leise", "Silențios", "Тихий", "Silencioso", "Silencieux"),
    "Balanced": ("Ausgewogen", "Echilibrat", "Сбалансированный", "Equilibrado", "Équilibré"),
    "Performance": ("Leistung", "Performanță", "Производительность", "Rendimiento", "Performance"),
    "Overboost": ("Overboost", "Overboost", "Овербуст", "Overboost", "Overboost"),
    "Custom": ("Benutzerdefiniert", "Personalizat", "Свой", "Personalizado", "Personnalisé"),
    "This laptop": ("Dieser Laptop", "Acest laptop", "Этот ноутбук", "Este portátil", "Cet ordinateur"),
    "Sensors": ("Sensoren", "Senzori", "Датчики", "Sensores", "Capteurs"),
    "Devices": ("Geräte", "Dispozitive", "Устройства", "Dispositivos", "Périphériques"),
    "Touchpad on": ("Touchpad an", "Touchpad pornit", "Тачпад вкл.", "Touchpad activado", "Pavé tactile activé"),
    "Touchpad off": ("Touchpad aus", "Touchpad oprit", "Тачпад выкл.", "Touchpad desactivado", "Pavé tactile désactivé"),
    "No touchpad found": ("Kein Touchpad gefunden", "Niciun touchpad găsit", "Тачпад не найден", "No se encontró ningún touchpad", "Aucun pavé tactile trouvé"),
    "No camera found": ("Keine Kamera gefunden", "Nicio cameră găsită", "Камера не найдена", "No se encontró ninguna cámara", "Aucune caméra trouvée"),
    "Turned-off devices stay off after a restart. A USB mouse keeps working when the touchpad is off.":
        ("Ausgeschaltete Geräte bleiben auch nach einem Neustart aus. Eine USB-Maus funktioniert weiter, wenn das Touchpad aus ist.",
         "Dispozitivele oprite rămân oprite și după repornire. Un mouse USB funcționează în continuare când touchpad-ul este oprit.",
         "Отключённые устройства остаются выключенными после перезагрузки. USB-мышь продолжает работать при выключенном тачпаде.",
         "Los dispositivos desactivados siguen así tras reiniciar. Un ratón USB sigue funcionando con el touchpad desactivado.",
         "Les périphériques désactivés le restent après un redémarrage. Une souris USB continue de fonctionner quand le pavé tactile est désactivé."),
    "no driver": ("kein Treiber", "fără driver", "нет драйвера", "sin controlador", "pas de pilote"),
    "Model": ("Modell", "Model", "Модель", "Modelo", "Modèle"),
    "Board": ("Mainboard", "Placă de bază", "Плата", "Placa base", "Carte mère"),
    "Processor": ("Prozessor", "Procesor", "Процессор", "Procesador", "Processeur"),
    "Graphics": ("Grafik", "Grafică", "Графика", "Gráficos", "Graphismes"),
    "Storage": ("Speicher", "Stocare", "Накопители", "Almacenamiento", "Stockage"),
    "System": ("System", "Sistem", "Система", "Sistema", "Système"),
    "Desktop": ("Desktop", "Desktop", "Рабочий стол", "Escritorio", "Bureau"),
    "%s, kernel %s": ("%s, Kernel %s", "%s, kernel %s", "%s, ядро %s", "%s, kernel %s", "%s, noyau %s"),
    "%s%% load, %s W": ("%s %% Last, %s W", "%s%% încărcare, %s W", "загрузка %s%%, %s Вт", "%s%% de carga, %s W", "charge %s %%, %s W"),
    "%.1f GHz avg": ("Ø %.1f GHz", "medie %.1f GHz", "в среднем %.1f ГГц", "%.1f GHz de media", "%.1f GHz en moyenne"),
    "asleep": ("schläft", "în repaus", "спит", "en reposo", "en veille"),
    "driver not loaded": ("Treiber nicht geladen", "driver neîncărcat", "драйвер не загружен", "controlador no cargado", "pilote non chargé"),
    "%s · governor %s · EPP %s · turbo %s": ("%s · Governor %s · EPP %s · Turbo %s", "%s · guvernator %s · EPP %s · turbo %s", "%s · регулятор %s · EPP %s · турбо %s", "%s · gobernador %s · EPP %s · turbo %s", "%s · gouverneur %s · EPP %s · turbo %s"),
    "%s  |  governor %s  |  EPP %s  |  turbo %s": ("%s  |  Governor %s  |  EPP %s  |  Turbo %s", "%s  |  guvernator %s  |  EPP %s  |  turbo %s", "%s  |  регулятор %s  |  EPP %s  |  турбо %s", "%s  |  gobernador %s  |  EPP %s  |  turbo %s", "%s  |  gouverneur %s  |  EPP %s  |  turbo %s"),
    "On adapter": ("Am Netzteil", "Pe alimentator", "От сети", "Con cargador", "Sur secteur"),
    "On battery": ("Im Akkubetrieb", "Pe baterie", "От батареи", "Con batería", "Sur batterie"),
    "Battery %s%% %s, %.1f W": ("Akku %s %% %s, %.1f W", "Baterie %s%% %s, %.1f W", "Батарея %s%% %s, %.1f Вт", "Batería %s%% %s, %.1f W", "Batterie %s %% %s, %.1f W"),
    "charging": ("lädt", "se încarcă", "заряжается", "cargando", "en charge"),
    "discharging": ("entlädt", "se descarcă", "разряжается", "descargando", "en décharge"),
    "full": ("voll", "plină", "заряжена", "llena", "pleine"),
    "not charging": ("lädt nicht", "nu se încarcă", "не заряжается", "sin cargar", "pas en charge"),
    "ACPI zone": ("ACPI-Zone", "Zonă ACPI", "Зона ACPI", "Zona ACPI", "Zone ACPI"),
    "CPU package": ("CPU-Gehäuse", "Pachet CPU", "Корпус ЦП", "Encapsulado de CPU", "Boîtier CPU"),
    "Chipset (PCH)": ("Chipsatz (PCH)", "Chipset (PCH)", "Чипсет (PCH)", "Chipset (PCH)", "Chipset (PCH)"),
    "Wi-Fi card": ("WLAN-Karte", "Placă Wi-Fi", "Wi-Fi-карта", "Tarjeta Wi-Fi", "Carte Wi-Fi"),
    "EC: CPU side": ("EC: CPU-Seite", "EC: partea CPU", "EC: сторона ЦП", "EC: lado de la CPU", "EC : côté CPU"),
    "EC: GPU side": ("EC: GPU-Seite", "EC: partea GPU", "EC: сторона ГП", "EC: lado de la GPU", "EC : côté GPU"),
    # ---- power ----
    "Quiet and cool. Turbo off, CPU capped at 70 %, lower idle fan speed.":
        ("Leise und kühl. Turbo aus, CPU auf 70 % begrenzt, niedrigere Lüfterdrehzahl im Leerlauf.", "Silențios și rece. Turbo oprit, CPU limitat la 70 %, turație mai mică în repaus.",
         "Тихо и прохладно. Турбо выкл., ЦП ограничен 70 %, ниже обороты в простое.", "Silencioso y fresco. Turbo desactivado, CPU limitada al 70 %, ventilador más lento en reposo.",
         "Silencieux et frais. Turbo désactivé, CPU limité à 70 %, ventilation réduite au repos."),
    "Everyday use. Full turbo when needed, efficient when idle.":
        ("Alltag. Voller Turbo bei Bedarf, sparsam im Leerlauf.", "Utilizare zilnică. Turbo complet la nevoie, eficient în repaus.", "Повседневная работа. Полный турбо при необходимости, экономно в простое.",
         "Uso diario. Turbo completo cuando hace falta, eficiente en reposo.", "Usage quotidien. Turbo complet si besoin, économe au repos."),
    "Games and builds. Performance governor and EPP.": ("Spiele und Kompilieren. Governor und EPP auf Leistung.", "Jocuri și compilări. Guvernator și EPP pe performanță.", "Игры и сборка. Регулятор и EPP на производительность.", "Juegos y compilación. Gobernador y EPP en rendimiento.", "Jeux et compilation. Gouverneur et EPP en performance."),
    "Maximum. Performance plus fans at full speed.": ("Maximum. Leistung und Lüfter auf voller Drehzahl.", "Maxim. Performanță plus ventilatoare la turație maximă.", "Максимум. Производительность и вентиляторы на полной скорости.", "Máximo. Rendimiento y ventiladores al máximo.", "Maximum. Performance et ventilateurs à pleine vitesse."),
    "Your own CPU settings from below.": ("Ihre eigenen CPU-Einstellungen von unten.", "Setările tale CPU de mai jos.", "Ваши собственные настройки ЦП ниже.", "Tus propios ajustes de CPU de abajo.", "Vos propres réglages CPU ci-dessous."),
    "Profiles combine power-profiles-daemon, the CPU governor, energy preference, turbo and the fans. Changing any CPU setting below switches to Custom.":
        ("Profile kombinieren power-profiles-daemon, den CPU-Governor, die Energiepräferenz, Turbo und die Lüfter. Jede Änderung einer CPU-Einstellung unten wechselt zu Benutzerdefiniert.",
         "Profilurile combină power-profiles-daemon, guvernatorul CPU, preferința energetică, turbo și ventilatoarele. Orice modificare CPU de mai jos trece pe Personalizat.",
         "Профили объединяют power-profiles-daemon, регулятор ЦП, энергопредпочтение, турбо и вентиляторы. Любое изменение настроек ЦП ниже включает «Свой».",
         "Los perfiles combinan power-profiles-daemon, el gobernador de CPU, la preferencia energética, el turbo y los ventiladores. Cambiar cualquier ajuste de CPU de abajo pasa a Personalizado.",
         "Les profils combinent power-profiles-daemon, le gouverneur CPU, la préférence énergétique, le turbo et les ventilateurs. Modifier un réglage CPU ci-dessous passe en Personnalisé."),
    "Use": ("Verwenden", "Folosește", "Включить", "Usar", "Utiliser"),
    "Switch automatically": ("Automatisch wechseln", "Comută automat", "Переключать автоматически", "Cambiar automáticamente", "Changer automatiquement"),
    "Change the profile when the adapter is plugged in or removed": ("Profil wechseln, wenn das Netzteil angeschlossen oder entfernt wird", "Schimbă profilul când alimentatorul este conectat sau scos", "Менять профиль при подключении или отключении адаптера", "Cambiar el perfil al conectar o desconectar el cargador", "Changer de profil quand l'adaptateur est branché ou débranché"),
    "Turbo boost": ("Turbo-Boost", "Turbo boost", "Турбо-буст", "Turbo boost", "Turbo boost"),
    "Scaling driver": ("Skalierungstreiber", "Driver de scalare", "Драйвер частоты", "Controlador de escalado", "Pilote de fréquence"),
    "Governor": ("Governor", "Guvernator", "Регулятор", "Gobernador", "Gouverneur"),
    "Energy preference (EPP)": ("Energiepräferenz (EPP)", "Preferință energetică (EPP)", "Энергопредпочтение (EPP)", "Preferencia energética (EPP)", "Préférence énergétique (EPP)"),
    "Minimum performance": ("Mindestleistung", "Performanță minimă", "Минимальная производительность", "Rendimiento mínimo", "Performance minimale"),
    "Maximum performance": ("Höchstleistung", "Performanță maximă", "Максимальная производительность", "Rendimiento máximo", "Performance maximale"),
    "Governor: %s": ("Governor: %s", "Guvernator: %s", "Регулятор: %s", "Gobernador: %s", "Gouverneur : %s"),
    "EPP: %s": ("EPP: %s", "EPP: %s", "EPP: %s", "EPP: %s", "EPP : %s"),
    "Turbo %s": ("Turbo %s", "Turbo %s", "Турбо %s", "Turbo %s", "Turbo %s"),
    "Automatic switching %s": ("Automatischer Wechsel %s", "Comutare automată %s", "Автопереключение %s", "Cambio automático %s", "Changement automatique %s"),
    "Core frequencies (MHz)": ("Kernfrequenzen (MHz)", "Frecvențe nuclee (MHz)", "Частоты ядер (МГц)", "Frecuencias de núcleo (MHz)", "Fréquences des cœurs (MHz)"),
    "CPU range %d-%d %%": ("CPU-Bereich %d-%d %%", "Interval CPU %d-%d %%", "Диапазон ЦП %d-%d %%", "Rango de CPU %d-%d %%", "Plage CPU %d-%d %%"),
    "not running": ("läuft nicht", "nu rulează", "не запущен", "no está en ejecución", "ne tourne pas"),
    # ---- fans ----
    "Fan control goes through the embedded controller (qc71_laptop driver). In curve mode the background service sets the speed every 2 seconds from the hottest of CPU and GPU; from 92 °C the fans always run at full speed.":
        ("Die Lüftersteuerung läuft über den Embedded Controller (Treiber qc71_laptop). Im Kurvenmodus setzt der Hintergrunddienst die Drehzahl alle 2 Sekunden nach dem heißeren von CPU und GPU; ab 92 °C laufen die Lüfter immer auf voller Drehzahl.",
         "Controlul ventilatoarelor trece prin controlerul încorporat (driverul qc71_laptop). În modul curbă, serviciul de fundal setează turația la fiecare 2 secunde după cel mai fierbinte dintre CPU și GPU; de la 92 °C ventilatoarele merg mereu la maxim.",
         "Вентиляторами управляет встроенный контроллер (драйвер qc71_laptop). В режиме кривой фоновая служба каждые 2 секунды задаёт скорость по самому горячему из ЦП и ГП; от 92 °C вентиляторы всегда работают на максимуме.",
         "El control de los ventiladores pasa por el controlador integrado (controlador qc71_laptop). En modo curva, el servicio en segundo plano fija la velocidad cada 2 segundos según la más caliente entre CPU y GPU; desde 92 °C los ventiladores van siempre al máximo.",
         "Le contrôle des ventilateurs passe par le contrôleur embarqué (pilote qc71_laptop). En mode courbe, le service d'arrière-plan règle la vitesse toutes les 2 secondes selon le plus chaud du CPU et du GPU ; à partir de 92 °C, les ventilateurs tournent toujours à fond."),
    "Mode": ("Modus", "Mod", "Режим", "Modo", "Mode"),
    "Automatic": ("Automatisch", "Automat", "Автоматически", "Automático", "Automatique"),
    "The EC decides (factory behaviour)": ("Der EC entscheidet (Werksverhalten)", "Decide EC-ul (comportament din fabrică)", "Решает EC (заводское поведение)", "Decide el EC (comportamiento de fábrica)", "L'EC décide (comportement d'usine)"),
    "Both fans at full speed": ("Beide Lüfter auf voller Drehzahl", "Ambele ventilatoare la maxim", "Оба вентилятора на полной скорости", "Ambos ventiladores al máximo", "Les deux ventilateurs à fond"),
    "Maximum": ("Maximum", "Maxim", "Максимум", "Máximo", "Maximum"),
    "Custom curve": ("Eigene Kurve", "Curbă personalizată", "Своя кривая", "Curva personalizada", "Courbe personnalisée"),
    "Your curve below, applied by xmg-ccd": ("Ihre Kurve unten, angewendet von xmg-ccd", "Curba ta de mai jos, aplicată de xmg-ccd", "Ваша кривая ниже, применяется xmg-ccd", "Tu curva de abajo, aplicada por xmg-ccd", "Votre courbe ci-dessous, appliquée par xmg-ccd"),
    "Fans: %s": ("Lüfter: %s", "Ventilatoare: %s", "Вентиляторы: %s", "Ventiladores: %s", "Ventilateurs : %s"),
    "Lower idle speed (25 % instead of 30 %)": ("Niedrigere Leerlaufdrehzahl (25 % statt 30 %)", "Turație mai mică în repaus (25 % în loc de 30 %)", "Ниже обороты в простое (25 % вместо 30 %)", "Velocidad en reposo más baja (25 % en vez de 30 %)", "Vitesse au repos réduite (25 % au lieu de 30 %)"),
    "Keep fans always on": ("Lüfter immer laufen lassen", "Ventilatoarele mereu pornite", "Вентиляторы всегда включены", "Ventiladores siempre encendidos", "Ventilateurs toujours actifs"),
    "Curve": ("Kurve", "Curbă", "Кривая", "Curva", "Courbe"),
    "Drag the points. Double-click adds a point, right-click removes one.": ("Punkte ziehen. Doppelklick fügt einen Punkt hinzu, Rechtsklick entfernt einen.", "Trage punctele. Dublu clic adaugă un punct, clic dreapta îl elimină.", "Перетаскивайте точки. Двойной щелчок добавляет точку, правый — удаляет.", "Arrastra los puntos. Doble clic añade un punto, clic derecho lo quita.", "Faites glisser les points. Un double-clic en ajoute un, un clic droit en retire un."),
    "Save curve": ("Kurve speichern", "Salvează curba", "Сохранить кривую", "Guardar curva", "Enregistrer la courbe"),
    "Reset": ("Zurücksetzen", "Resetează", "Сбросить", "Restablecer", "Réinitialiser"),
    "Now": ("Jetzt", "Acum", "Сейчас", "Ahora", "Maintenant"),
    "now %.0f°": ("jetzt %.0f°", "acum %.0f°", "сейчас %.0f°", "ahora %.0f°", "maintenant %.0f°"),
    "Fan curve saved": ("Lüfterkurve gespeichert", "Curba ventilatoarelor salvată", "Кривая вентиляторов сохранена", "Curva de ventilador guardada", "Courbe de ventilation enregistrée"),
    "The qc71_laptop driver is not loaded, so fan control is off. See BIOS and drivers.": ("Der Treiber qc71_laptop ist nicht geladen, daher ist die Lüftersteuerung aus. Siehe BIOS und Treiber.", "Driverul qc71_laptop nu este încărcat, deci controlul ventilatoarelor este oprit. Vezi BIOS și drivere.", "Драйвер qc71_laptop не загружен, управление вентиляторами отключено. См. «BIOS и драйверы».", "El controlador qc71_laptop no está cargado, así que el control de ventiladores está desactivado. Ver BIOS y controladores.", "Le pilote qc71_laptop n'est pas chargé : le contrôle des ventilateurs est désactivé. Voir BIOS et pilotes."),
    "CPU fan %s rpm, GPU fan %s rpm  |  CPU %s, GPU side %s%s": ("CPU-Lüfter %s U/min, GPU-Lüfter %s U/min  |  CPU %s, GPU-Seite %s%s", "Ventilator CPU %s rpm, ventilator GPU %s rpm  |  CPU %s, partea GPU %s%s", "Вентилятор ЦП %s об/мин, ГП %s об/мин  |  ЦП %s, сторона ГП %s%s", "Ventilador CPU %s rpm, ventilador GPU %s rpm  |  CPU %s, lado GPU %s%s", "Ventilateur CPU %s tr/min, GPU %s tr/min  |  CPU %s, côté GPU %s%s"),
    # ---- keyboard ----
    "Per-key RGB through the ITE 8291 controller. The background service drives the keyboard, so animated effects keep running after you close this window. Keep after restart makes the choice permanent.":
        ("Einzeltasten-RGB über den ITE-8291-Controller. Der Hintergrunddienst steuert die Tastatur, daher laufen animierte Effekte weiter, wenn Sie dieses Fenster schließen. „Nach Neustart behalten“ macht die Wahl dauerhaft.",
         "RGB pe fiecare tastă prin controlerul ITE 8291. Serviciul de fundal controlează tastatura, așa că efectele animate continuă după ce închizi fereastra. „Păstrează după repornire” face alegerea permanentă.",
         "Подсветка RGB каждой клавиши через контроллер ITE 8291. Клавиатурой управляет фоновая служба, поэтому анимации продолжаются после закрытия окна. «Сохранить после перезагрузки» делает выбор постоянным.",
         "RGB por tecla mediante el controlador ITE 8291. El servicio en segundo plano maneja el teclado, así que los efectos animados siguen al cerrar esta ventana. «Mantener tras reiniciar» hace permanente la elección.",
         "RVB par touche via le contrôleur ITE 8291. Le service d'arrière-plan pilote le clavier : les effets animés continuent après la fermeture de cette fenêtre. « Conserver après redémarrage » rend le choix permanent."),
    "Profiles": ("Profile", "Profiluri", "Профили", "Perfiles", "Profils"),
    "Save as profile…": ("Als Profil speichern…", "Salvează ca profil…", "Сохранить как профиль…", "Guardar como perfil…", "Enregistrer comme profil…"),
    "Delete": ("Löschen", "Șterge", "Удалить", "Eliminar", "Supprimer"),
    "Single colour": ("Einfarbig", "O singură culoare", "Один цвет", "Un color", "Une couleur"),
    "Multicolour": ("Mehrfarbig", "Multicolor", "Многоцветный", "Multicolor", "Multicolore"),
    "React to key presses": ("Auf Tastendruck reagieren", "Reacționează la apăsări", "Реагировать на нажатия", "Reaccionar a las pulsaciones", "Réagir aux frappes"),
    "Effect": ("Effekt", "Efect", "Эффект", "Efecto", "Effet"),
    "Speed": ("Geschwindigkeit", "Viteză", "Скорость", "Velocidad", "Vitesse"),
    "Direction": ("Richtung", "Direcție", "Направление", "Dirección", "Direction"),
    "Colour": ("Farbe", "Culoare", "Цвет", "Color", "Couleur"),
    "Pick a colour": ("Farbe wählen", "Alege o culoare", "Выберите цвет", "Elige un color", "Choisir une couleur"),
    "Hardware effects": ("Hardware-Effekte", "Efecte hardware", "Аппаратные эффекты", "Efectos de hardware", "Effets matériels"),
    "Find key": ("Taste finden", "Găsește tasta", "Найти клавишу", "Buscar tecla", "Trouver la touche"),
    "Click a cell to light only that key on the keyboard": ("Klicken Sie auf ein Feld, um nur diese Taste zu beleuchten", "Clic pe o celulă pentru a aprinde doar acea tastă", "Щёлкните ячейку, чтобы подсветить только эту клавишу", "Haz clic en una celda para iluminar solo esa tecla", "Cliquez sur une case pour éclairer uniquement cette touche"),
    "Clear keys": ("Tasten leeren", "Golește tastele", "Очистить клавиши", "Borrar teclas", "Effacer les touches"),
    "Background": ("Hintergrund", "Fundal", "Фон", "Fondo", "Arrière-plan"),
    "Paint": ("Malen", "Pictează", "Рисовать", "Pintar", "Peindre"),
    "Gradient from paint to": ("Verlauf von Malfarbe zu", "Degradeu de la culoarea pensulei la", "Градиент от цвета кисти к", "Degradado del color de pintura a", "Dégradé de la couleur de peinture vers"),
    "Fill every key with a gradient": ("Alle Tasten mit einem Verlauf füllen", "Umple toate tastele cu un degradeu", "Залить все клавиши градиентом", "Rellenar todas las teclas con un degradado", "Remplir toutes les touches d'un dégradé"),
    "Random colours": ("Zufallsfarben", "Culori aleatorii", "Случайные цвета", "Colores aleatorios", "Couleurs aléatoires"),
    "Left button paints, right button clears. Labels are approximate: the matrix is 16 × 6 positions, row 0 is the bottom row.":
        ("Linke Taste malt, rechte Taste löscht. Beschriftungen sind ungefähr: die Matrix hat 16 × 6 Positionen, Reihe 0 ist die unterste.", "Butonul stâng pictează, cel drept șterge. Etichetele sunt aproximative: matricea are 16 × 6 poziții, rândul 0 este cel de jos.",
         "Левая кнопка рисует, правая стирает. Подписи приблизительны: матрица 16 × 6, строка 0 — нижняя.", "El botón izquierdo pinta, el derecho borra. Las etiquetas son aproximadas: la matriz tiene 16 × 6 posiciones, la fila 0 es la de abajo.",
         "Le bouton gauche peint, le droit efface. Les libellés sont approximatifs : la matrice compte 16 × 6 positions, la rangée 0 est en bas."),
    "Per key": ("Pro Taste", "Pe fiecare tastă", "По клавишам", "Por tecla", "Par touche"),
    "The colours drift through the spectrum. Starlight, Ripple rings, Spectrum and Rainbow wave: every key gets its own colour.":
        ("Die Farben wandern durch das Spektrum. Starlight, Ripple rings, Spectrum und Rainbow wave: jede Taste bekommt ihre eigene Farbe.", "Culorile trec prin spectru. Starlight, Ripple rings, Spectrum și Rainbow wave: fiecare tastă primește propria culoare.",
         "Цвета плавно проходят по спектру. Starlight, Ripple rings, Spectrum и Rainbow wave: у каждой клавиши свой цвет.", "Los colores recorren el espectro. Starlight, Ripple rings, Spectrum y Rainbow wave: cada tecla tiene su propio color.",
         "Les couleurs parcourent le spectre. Starlight, Ripple rings, Spectrum et Rainbow wave : chaque touche a sa propre couleur."),
    "Designs": ("Designs", "Modele", "Дизайны", "Diseños", "Motifs"),
    "Colours": ("Farben", "Culori", "Цвета", "Colores", "Couleurs"),
    "Animated": ("Animiert", "Animat", "Анимация", "Animado", "Animé"),
    "Brightness": ("Helligkeit", "Luminozitate", "Яркость", "Brillo", "Luminosité"),
    "Keep after restart": ("Nach Neustart behalten", "Păstrează după repornire", "Сохранить после перезагрузки", "Mantener tras reiniciar", "Conserver après redémarrage"),
    "Apply": ("Anwenden", "Aplică", "Применить", "Aplicar", "Appliquer"),
    "Turn off": ("Ausschalten", "Oprește", "Выключить", "Apagar", "Éteindre"),
    "Keys and lightbar": ("Tasten und Leuchtleiste", "Taste și bară luminoasă", "Клавиши и световая полоса", "Teclas y barra de luz", "Touches et barre lumineuse"),
    "Fn lock (F1-F12 send media/brightness keys)": ("Fn-Sperre (F1-F12 senden Medien-/Helligkeitstasten)", "Fn lock (F1-F12 trimit taste media/luminozitate)", "Fn lock (F1-F12 работают как медиа-клавиши/яркость)", "Bloqueo Fn (F1-F12 envían teclas multimedia/brillo)", "Verrouillage Fn (F1-F12 envoient les touches multimédia/luminosité)"),
    "Disable the Super (Windows) key": ("Super-(Windows-)Taste deaktivieren", "Dezactivează tasta Super (Windows)", "Отключить клавишу Super (Windows)", "Desactivar la tecla Super (Windows)", "Désactiver la touche Super (Windows)"),
    "Lightbar on": ("Leuchtleiste an", "Bară luminoasă pornită", "Световая полоса вкл.", "Barra de luz encendida", "Barre lumineuse activée"),
    "Rainbow": ("Regenbogen", "Curcubeu", "Радуга", "Arcoíris", "Arc-en-ciel"),
    "Your profiles": ("Ihre Profile", "Profilurile tale", "Ваши профили", "Tus perfiles", "Vos profils"),
    "Name:": ("Name:", "Nume:", "Имя:", "Nombre:", "Nom :"),
    "Save profile": ("Profil speichern", "Salvează profilul", "Сохранить профиль", "Guardar perfil", "Enregistrer le profil"),
    "Saved profile %s": ("Profil %s gespeichert", "Profilul %s salvat", "Профиль %s сохранён", "Perfil %s guardado", "Profil %s enregistré"),
    "Only your own profiles (★) can be deleted": ("Nur eigene Profile (★) können gelöscht werden", "Doar profilurile proprii (★) pot fi șterse", "Удалять можно только свои профили (★)", "Solo se pueden eliminar tus propios perfiles (★)", "Seuls vos propres profils (★) peuvent être supprimés"),
    "random replaces the chosen colours (Starlight keeps its background colour)": ("„random“ ersetzt die gewählten Farben (Starlight behält seine Hintergrundfarbe)", "„random” înlocuiește culorile alese (Starlight își păstrează culoarea de fundal)", "random заменяет выбранные цвета (Starlight сохраняет цвет фона)", "random sustituye los colores elegidos (Starlight mantiene su color de fondo)", "random remplace les couleurs choisies (Starlight garde sa couleur de fond)"),
    "Lit row %d, column %d (%s)": ("Reihe %d, Spalte %d beleuchtet (%s)", "Aprins rândul %d, coloana %d (%s)", "Подсвечены строка %d, столбец %d (%s)", "Iluminada fila %d, columna %d (%s)", "Rangée %d, colonne %d allumée (%s)"),
    " (until restart)": (" (bis zum Neustart)", " (până la repornire)", " (до перезагрузки)", " (hasta reiniciar)", " (jusqu'au redémarrage)"),
    "Keyboard: %s%s": ("Tastatur: %s%s", "Tastatură: %s%s", "Клавиатура: %s%s", "Teclado: %s%s", "Clavier : %s%s"),
    "Keyboard: %s": ("Tastatur: %s", "Tastatură: %s", "Клавиатура: %s", "Teclado: %s", "Clavier : %s"),
    "Animated effects run in the xmg-ccd service, which is not running: sudo systemctl enable --now xmg-ccd":
        ("Animierte Effekte laufen im Dienst xmg-ccd, der nicht läuft: sudo systemctl enable --now xmg-ccd", "Efectele animate rulează în serviciul xmg-ccd, care nu rulează: sudo systemctl enable --now xmg-ccd",
         "Анимации работают в службе xmg-ccd, которая не запущена: sudo systemctl enable --now xmg-ccd", "Los efectos animados funcionan en el servicio xmg-ccd, que no está en ejecución: sudo systemctl enable --now xmg-ccd",
         "Les effets animés tournent dans le service xmg-ccd, qui n'est pas actif : sudo systemctl enable --now xmg-ccd"),
    "Keyboard lighting applied (service not running)": ("Tastaturbeleuchtung angewendet (Dienst läuft nicht)", "Iluminarea tastaturii aplicată (serviciul nu rulează)", "Подсветка применена (служба не запущена)", "Iluminación del teclado aplicada (servicio no en ejecución)", "Éclairage du clavier appliqué (service inactif)"),
    "Controller: ITE 8291 (%s:%s, USB %s)": ("Controller: ITE 8291 (%s:%s, USB %s)", "Controler: ITE 8291 (%s:%s, USB %s)", "Контроллер: ITE 8291 (%s:%s, USB %s)", "Controlador: ITE 8291 (%s:%s, USB %s)", "Contrôleur : ITE 8291 (%s:%s, USB %s)"),
    "Controller: ITE 8291": ("Controller: ITE 8291", "Controler: ITE 8291", "Контроллер: ITE 8291", "Controlador: ITE 8291", "Contrôleur : ITE 8291"),
    "Keyboard lighting is not available: %s.": ("Tastaturbeleuchtung nicht verfügbar: %s.", "Iluminarea tastaturii nu este disponibilă: %s.", "Подсветка клавиатуры недоступна: %s.", "La iluminación del teclado no está disponible: %s.", "L'éclairage du clavier n'est pas disponible : %s."),
    # ---- battery ----
    "Keeping a laptop that is mostly plugged in at 60-80 % slows down wear. The limit is stored in the embedded controller.":
        ("Einen meist angeschlossenen Laptop bei 60-80 % zu halten, verlangsamt den Verschleiß. Die Grenze wird im Embedded Controller gespeichert.", "Menținerea la 60-80 % a unui laptop ținut mai mult la priză încetinește uzura. Limita este stocată în controlerul încorporat.",
         "Если ноутбук почти всегда подключён, ограничение 60-80 % замедляет износ. Предел хранится во встроенном контроллере.", "Mantener al 60-80 % un portátil casi siempre enchufado frena el desgaste. El límite se guarda en el controlador integrado.",
         "Maintenir à 60-80 % un portable presque toujours branché ralentit l'usure. La limite est stockée dans le contrôleur embarqué."),
    "Charge": ("Ladung", "Încărcare", "Заряд", "Carga", "Charge"),
    "% of design": ("% Nennwert", "% nominal", "% номинала", "% original", "% nominal"),
    "Health": ("Zustand", "Stare", "Состояние", "Salud", "Santé"),
    "Details": ("Details", "Detalii", "Подробности", "Detalles", "Détails"),
    "Charge limit": ("Ladegrenze", "Limită de încărcare", "Предел заряда", "Límite de carga", "Limite de charge"),
    "100 % - full": ("100 % – voll", "100 % – complet", "100 % – полностью", "100 % – completa", "100 % – pleine"),
    "60 % - always plugged in": ("60 % – immer angeschlossen", "60 % – mereu la priză", "60 % – всегда от сети", "60 % – siempre enchufado", "60 % – toujours branché"),
    "80 % - mostly plugged in": ("80 % – meist angeschlossen", "80 % – mai mult la priză", "80 % – в основном от сети", "80 % – casi siempre enchufado", "80 % – surtout branché"),
    "Charge limit %d %%": ("Ladegrenze %d %%", "Limită de încărcare %d %%", "Предел заряда %d %%", "Límite de carga %d %%", "Limite de charge %d %%"),
    "Needs the qc71_laptop driver (see BIOS and drivers).": ("Benötigt den Treiber qc71_laptop (siehe BIOS und Treiber).", "Necesită driverul qc71_laptop (vezi BIOS și drivere).", "Нужен драйвер qc71_laptop (см. «BIOS и драйверы»).", "Necesita el controlador qc71_laptop (ver BIOS y controladores).", "Nécessite le pilote qc71_laptop (voir BIOS et pilotes)."),
    "%.1f of %.1f Wh": ("%.1f von %.1f Wh", "%.1f din %.1f Wh", "%.1f из %.1f Вт·ч", "%.1f de %.1f Wh", "%.1f sur %.1f Wh"),
    "Discharging": ("Entladen", "Descărcare", "Разрядка", "Descargando", "Décharge"),
    "to limit": ("bis zur Grenze", "până la limită", "до предела", "hasta el límite", "jusqu'à la limite"),
    "Status": ("Status", "Stare", "Состояние", "Estado", "État"),
    "adapter connected": ("Netzteil angeschlossen", "alimentator conectat", "адаптер подключён", "cargador conectado", "adaptateur branché"),
    "on battery": ("im Akkubetrieb", "pe baterie", "от батареи", "con batería", "sur batterie"),
    "Energy now": ("Energie jetzt", "Energie acum", "Энергия сейчас", "Energía actual", "Énergie actuelle"),
    "Charge cycles": ("Ladezyklen", "Cicluri de încărcare", "Циклы заряда", "Ciclos de carga", "Cycles de charge"),
    "Voltage": ("Spannung", "Tensiune", "Напряжение", "Voltaje", "Tension"),
    # ---- wireless ----
    "Wi-Fi": ("WLAN", "Wi-Fi", "Wi-Fi", "Wi-Fi", "Wi-Fi"),
    "Wi-Fi on": ("WLAN an", "Wi-Fi pornit", "Wi-Fi вкл.", "Wi-Fi activado", "Wi-Fi activé"),
    "Power saving (may add latency in games)": ("Energiesparen (kann in Spielen die Latenz erhöhen)", "Economisire energie (poate crește latența în jocuri)", "Энергосбережение (может увеличить задержку в играх)", "Ahorro de energía (puede añadir latencia en juegos)", "Économie d'énergie (peut ajouter de la latence en jeu)"),
    "Scan": ("Suchen", "Scanează", "Поиск", "Buscar", "Rechercher"),
    "Network": ("Netzwerk", "Rețea", "Сеть", "Red", "Réseau"),
    "Security": ("Sicherheit", "Securitate", "Защита", "Seguridad", "Sécurité"),
    "Signal": ("Signal", "Semnal", "Сигнал", "Señal", "Signal"),
    "Connect": ("Verbinden", "Conectează", "Подключить", "Conectar", "Connecter"),
    "Disconnect": ("Trennen", "Deconectează", "Отключить", "Desconectar", "Déconnecter"),
    "Network settings": ("Netzwerkeinstellungen", "Setări rețea", "Параметры сети", "Ajustes de red", "Paramètres réseau"),
    "Bluetooth on": ("Bluetooth an", "Bluetooth pornit", "Bluetooth вкл.", "Bluetooth activado", "Bluetooth activé"),
    "Pair a device…": ("Gerät koppeln…", "Asociază un dispozitiv…", "Подключить устройство…", "Emparejar un dispositivo…", "Associer un appareil…"),
    "Address": ("Adresse", "Adresă", "Адрес", "Dirección", "Adresse"),
    "Device": ("Gerät", "Dispozitiv", "Устройство", "Dispositivo", "Appareil"),
    "State": ("Zustand", "Stare", "Состояние", "Estado", "État"),
    "Remove": ("Entfernen", "Elimină", "Удалить", "Quitar", "Retirer"),
    "System Settings not found": ("Systemeinstellungen nicht gefunden", "Setările de sistem nu au fost găsite", "Параметры системы не найдены", "No se encontró la Configuración del sistema", "Paramètres système introuvables"),
    "NetworkManager (nmcli) is not installed": ("NetworkManager (nmcli) ist nicht installiert", "NetworkManager (nmcli) nu este instalat", "NetworkManager (nmcli) не установлен", "NetworkManager (nmcli) no está instalado", "NetworkManager (nmcli) n'est pas installé"),
    "Connect to %s": ("Mit %s verbinden", "Conectare la %s", "Подключение к %s", "Conectar a %s", "Se connecter à %s"),
    "Password:": ("Passwort:", "Parolă:", "Пароль:", "Contraseña:", "Mot de passe :"),
    "Connecting to %s…": ("Verbinde mit %s…", "Se conectează la %s…", "Подключение к %s…", "Conectando a %s…", "Connexion à %s…"),
    "Connected to %s": ("Verbunden mit %s", "Conectat la %s", "Подключено к %s", "Conectado a %s", "Connecté à %s"),
    "bluez-utils (bluetoothctl) is not installed": ("bluez-utils (bluetoothctl) ist nicht installiert", "bluez-utils (bluetoothctl) nu este instalat", "bluez-utils (bluetoothctl) не установлен", "bluez-utils (bluetoothctl) no está instalado", "bluez-utils (bluetoothctl) n'est pas installé"),
    "Hardware switch is off": ("Hardwareschalter ist aus", "Comutatorul hardware este oprit", "Аппаратный выключатель выключен", "El interruptor de hardware está apagado", "L'interrupteur matériel est désactivé"),
    "No adapter / service not running (systemctl enable --now bluetooth)": ("Kein Adapter / Dienst läuft nicht (systemctl enable --now bluetooth)", "Niciun adaptor / serviciul nu rulează (systemctl enable --now bluetooth)", "Нет адаптера / служба не запущена (systemctl enable --now bluetooth)", "Sin adaptador / servicio no en ejecución (systemctl enable --now bluetooth)", "Pas d'adaptateur / service inactif (systemctl enable --now bluetooth)"),
    "Paired": ("Gekoppelt", "Asociat", "Сопряжено", "Emparejado", "Associé"),
    "Forget %s?": ("%s vergessen?", "Uiți %s?", "Забыть %s?", "¿Olvidar %s?", "Oublier %s ?"),
    "Bluetooth: %s %s…": ("Bluetooth: %s %s…", "Bluetooth: %s %s…", "Bluetooth: %s %s…", "Bluetooth: %s %s…", "Bluetooth : %s %s…"),
    # ---- camera ----
    "Turning the camera off removes it from the USB bus, so no program can use it until you turn it on again. The choice is kept after restart.":
        ("Das Ausschalten entfernt die Kamera vom USB-Bus, sodass kein Programm sie nutzen kann, bis Sie sie wieder einschalten. Die Wahl bleibt nach einem Neustart erhalten.",
         "Oprirea camerei o scoate de pe magistrala USB, așa că niciun program nu o poate folosi până o pornești din nou. Alegerea se păstrează după repornire.",
         "Выключение убирает камеру с шины USB, и ни одна программа не сможет её использовать, пока вы её снова не включите. Выбор сохраняется после перезагрузки.",
         "Apagar la cámara la quita del bus USB, así que ningún programa puede usarla hasta que la vuelvas a encender. La elección se mantiene tras reiniciar.",
         "Éteindre la caméra la retire du bus USB : aucun programme ne peut l'utiliser tant que vous ne la rallumez pas. Le choix est conservé après redémarrage."),
    "Webcam": ("Webcam", "Cameră web", "Веб-камера", "Cámara web", "Webcam"),
    "Camera on": ("Kamera an", "Cameră pornită", "Камера вкл.", "Cámara activada", "Caméra activée"),
    "Camera off": ("Kamera aus", "Cameră oprită", "Камера выкл.", "Cámara desactivada", "Caméra désactivée"),
    "Camera %s": ("Kamera %s", "Cameră %s", "Камера %s", "Cámara %s", "Caméra %s"),
    "Touchpad %s": ("Touchpad %s", "Touchpad %s", "Тачпад %s", "Touchpad %s", "Pavé tactile %s"),
    "Image": ("Bild", "Imagine", "Изображение", "Imagen", "Image"),
    "Reset to defaults": ("Auf Standard zurücksetzen", "Resetează la implicit", "Сбросить по умолчанию", "Restablecer valores", "Valeurs par défaut"),
    "Open camera app": ("Kamera-App öffnen", "Deschide aplicația cameră", "Открыть приложение камеры", "Abrir la app de cámara", "Ouvrir l'appli caméra"),
    "No USB camera found.": ("Keine USB-Kamera gefunden.", "Nicio cameră USB găsită.", "USB-камера не найдена.", "No se encontró ninguna cámara USB.", "Aucune caméra USB trouvée."),
    "in use right now": ("wird gerade benutzt", "este folosită acum", "сейчас используется", "en uso ahora mismo", "en cours d'utilisation"),
    "The camera is off.": ("Die Kamera ist aus.", "Camera este oprită.", "Камера выключена.", "La cámara está apagada.", "La caméra est éteinte."),
    "Install v4l-utils for image controls.": ("Installieren Sie v4l-utils für die Bildeinstellungen.", "Instalează v4l-utils pentru controalele imaginii.", "Установите v4l-utils для настроек изображения.", "Instala v4l-utils para los controles de imagen.", "Installez v4l-utils pour les réglages d'image."),
    # ---- BIOS and drivers ----
    "Firmware": ("Firmware", "Firmware", "Прошивка", "Firmware", "Micrologiciel"),
    "Update or roll back the BIOS": ("BIOS aktualisieren oder zurücksetzen", "Actualizează sau revino la BIOS anterior", "Обновить или откатить BIOS", "Actualizar o revertir la BIOS", "Mettre à jour ou rétrograder le BIOS"),
    "XMG publishes BIOS updates for this board (Intel LAPQC71) as a package with a UEFI capsule (.cap) and a F7 file (.bio). Download it from XMG support for your exact model and keep the adapter connected the whole time.":
        ("XMG veröffentlicht BIOS-Updates für dieses Board (Intel LAPQC71) als Paket mit UEFI-Kapsel (.cap) und F7-Datei (.bio). Laden Sie es beim XMG-Support für Ihr genaues Modell herunter und lassen Sie das Netzteil die ganze Zeit angeschlossen.",
         "XMG publică actualizări BIOS pentru această placă (Intel LAPQC71) ca pachet cu o capsulă UEFI (.cap) și un fișier F7 (.bio). Descarcă-l de la suportul XMG pentru modelul tău exact și ține alimentatorul conectat tot timpul.",
         "XMG выпускает обновления BIOS для этой платы (Intel LAPQC71) в виде пакета с UEFI-капсулой (.cap) и файлом F7 (.bio). Скачайте его на сайте поддержки XMG для вашей модели и держите адаптер подключённым всё время.",
         "XMG publica actualizaciones de BIOS para esta placa (Intel LAPQC71) como paquete con una cápsula UEFI (.cap) y un archivo F7 (.bio). Descárgalo del soporte de XMG para tu modelo exacto y mantén el cargador conectado todo el tiempo.",
         "XMG publie les mises à jour du BIOS de cette carte (Intel LAPQC71) sous forme de paquet avec une capsule UEFI (.cap) et un fichier F7 (.bio). Téléchargez-le sur le support XMG pour votre modèle exact et gardez l'adaptateur branché tout du long."),
    "Back up current BIOS": ("Aktuelles BIOS sichern", "Salvează BIOS-ul curent", "Сохранить текущий BIOS", "Copia de la BIOS actual", "Sauvegarder le BIOS actuel"),
    "Reads the BIOS region with flashrom into ~/XMG-BIOS-backups (read only)": ("Liest den BIOS-Bereich mit flashrom nach ~/XMG-BIOS-backups (nur lesen)", "Citește regiunea BIOS cu flashrom în ~/XMG-BIOS-backups (doar citire)", "Читает область BIOS через flashrom в ~/XMG-BIOS-backups (только чтение)", "Lee la región de la BIOS con flashrom en ~/XMG-BIOS-backups (solo lectura)", "Lit la région BIOS avec flashrom dans ~/XMG-BIOS-backups (lecture seule)"),
    "Install capsule file…": ("Kapseldatei installieren…", "Instalează fișierul capsulă…", "Установить файл капсулы…", "Instalar archivo de cápsula…", "Installer un fichier capsule…"),
    "Check fwupd (LVFS)": ("fwupd prüfen (LVFS)", "Verifică fwupd (LVFS)", "Проверить fwupd (LVFS)", "Comprobar fwupd (LVFS)", "Vérifier fwupd (LVFS)"),
    "Roll back with fwupd": ("Mit fwupd zurücksetzen", "Revino înapoi cu fwupd", "Откатить через fwupd", "Revertir con fwupd", "Rétrograder avec fwupd"),
    "Without the capsule route: copy the .bio file to a FAT32 USB stick, reboot, press F7 at the XMG/Intel logo and choose the file. Older .bio files can be flashed the same way unless the BIOS blocks the downgrade (security revision).":
        ("Ohne Kapsel: die .bio-Datei auf einen FAT32-USB-Stick kopieren, neu starten, beim XMG/Intel-Logo F7 drücken und die Datei wählen. Ältere .bio-Dateien lassen sich genauso flashen, außer das BIOS blockiert das Downgrade (Security Revision).",
         "Fără capsulă: copiază fișierul .bio pe un stick USB FAT32, repornește, apasă F7 la logo-ul XMG/Intel și alege fișierul. Fișierele .bio mai vechi se pot scrie la fel, dacă BIOS-ul nu blochează retrogradarea (revizie de securitate).",
         "Без капсулы: скопируйте файл .bio на флешку FAT32, перезагрузитесь, нажмите F7 на логотипе XMG/Intel и выберите файл. Старые файлы .bio прошиваются так же, если BIOS не блокирует откат (security revision).",
         "Sin cápsula: copia el archivo .bio a una memoria USB FAT32, reinicia, pulsa F7 en el logo de XMG/Intel y elige el archivo. Los .bio antiguos se pueden grabar igual salvo que la BIOS bloquee la vuelta atrás (revisión de seguridad).",
         "Sans capsule : copiez le fichier .bio sur une clé USB FAT32, redémarrez, appuyez sur F7 au logo XMG/Intel et choisissez le fichier. Les anciens .bio se flashent de la même façon, sauf si le BIOS bloque la rétrogradation (révision de sécurité)."),
    "Drivers and services": ("Treiber und Dienste", "Drivere și servicii", "Драйверы и службы", "Controladores y servicios", "Pilotes et services"),
    "Start the background service (xmg-ccd) at boot": ("Hintergrunddienst (xmg-ccd) beim Booten starten", "Pornește serviciul de fundal (xmg-ccd) la boot", "Запускать фоновую службу (xmg-ccd) при загрузке", "Iniciar el servicio en segundo plano (xmg-ccd) al arrancar", "Démarrer le service d'arrière-plan (xmg-ccd) au démarrage"),
    "Start service": ("Dienst starten", "Pornește serviciul", "Запустить службу", "Iniciar servicio", "Démarrer le service"),
    "Restart service": ("Dienst neu starten", "Repornește serviciul", "Перезапустить службу", "Reiniciar servicio", "Redémarrer le service"),
    "Stop service": ("Dienst stoppen", "Oprește serviciul", "Остановить службу", "Detener servicio", "Arrêter le service"),
    "Load EC driver": ("EC-Treiber laden", "Încarcă driverul EC", "Загрузить драйвер EC", "Cargar controlador EC", "Charger le pilote EC"),
    "qc71_laptop loaded": ("qc71_laptop geladen", "qc71_laptop încărcat", "qc71_laptop загружен", "qc71_laptop cargado", "qc71_laptop chargé"),
    "Re-apply saved settings": ("Gespeicherte Einstellungen erneut anwenden", "Reaplică setările salvate", "Применить сохранённые настройки снова", "Volver a aplicar los ajustes guardados", "Réappliquer les réglages enregistrés"),
    "Settings applied": ("Einstellungen angewendet", "Setări aplicate", "Настройки применены", "Ajustes aplicados", "Réglages appliqués"),
    "Update system": ("System aktualisieren", "Actualizează sistemul", "Обновить систему", "Actualizar el sistema", "Mettre à jour le système"),
    "Service log": ("Dienstprotokoll", "Jurnal serviciu", "Журнал службы", "Registro del servicio", "Journal du service"),
    "Log and diagnostics": ("Protokoll und Diagnose", "Jurnal și diagnosticare", "Журнал и диагностика", "Registro y diagnóstico", "Journal et diagnostic"),
    "Everything the app does and every error goes to a text file:": ("Alles, was die App tut, und jeder Fehler landet in einer Textdatei:", "Tot ce face aplicația și fiecare eroare ajung într-un fișier text:", "Все действия приложения и ошибки записываются в текстовый файл:", "Todo lo que hace la app y cada error se guardan en un archivo de texto:", "Tout ce que fait l'appli et chaque erreur vont dans un fichier texte :"),
    "Add system report and open": ("Systembericht anhängen und öffnen", "Adaugă raportul de sistem și deschide", "Добавить отчёт о системе и открыть", "Añadir informe del sistema y abrir", "Ajouter un rapport système et ouvrir"),
    "Appends USB, driver, service and journal details to the log, then opens it": ("Hängt USB-, Treiber-, Dienst- und Journal-Details an das Protokoll an und öffnet es", "Adaugă detalii USB, drivere, servicii și jurnal în jurnal, apoi îl deschide", "Добавляет в журнал сведения об USB, драйверах, службах и журнале системы, затем открывает его", "Añade al registro detalles de USB, controladores, servicios y journal, y lo abre", "Ajoute au journal les détails USB, pilotes, services et journal système, puis l'ouvre"),
    "Collecting the system report…": ("Systembericht wird gesammelt…", "Se colectează raportul de sistem…", "Сбор отчёта о системе…", "Recopilando el informe del sistema…", "Collecte du rapport système…"),
    "Clear log": ("Protokoll leeren", "Golește jurnalul", "Очистить журнал", "Vaciar registro", "Vider le journal"),
    "Log cleared": ("Protokoll geleert", "Jurnal golit", "Журнал очищен", "Registro vaciado", "Journal vidé"),
    "Detailed log (keyboard USB traffic)": ("Ausführliches Protokoll (Tastatur-USB-Verkehr)", "Jurnal detaliat (trafic USB tastatură)", "Подробный журнал (USB-обмен клавиатуры)", "Registro detallado (tráfico USB del teclado)", "Journal détaillé (trafic USB du clavier)"),
    "EC firmware": ("EC-Firmware", "Firmware EC", "Прошивка EC", "Firmware del EC", "Micrologiciel EC"),
    "Secure Boot": ("Secure Boot", "Secure Boot", "Secure Boot", "Arranque seguro", "Secure Boot"),
    "Capsule (ESRT)": ("Kapsel (ESRT)", "Capsulă (ESRT)", "Капсула (ESRT)", "Cápsula (ESRT)", "Capsule (ESRT)"),
    "version %d, lowest accepted %d, last attempt: %s": ("Version %d, niedrigste akzeptierte %d, letzter Versuch: %s", "versiunea %d, cea mai mică acceptată %d, ultima încercare: %s", "версия %d, минимально допустимая %d, последняя попытка: %s", "versión %d, mínima aceptada %d, último intento: %s", "version %d, minimum accepté %d, dernière tentative : %s"),
    "This firmware accepts capsules from Linux. Rolling back is possible down to capsule version %d; the firmware rejects anything older.":
        ("Diese Firmware akzeptiert Kapseln aus Linux. Zurücksetzen ist bis Kapselversion %d möglich; ältere lehnt die Firmware ab.", "Acest firmware acceptă capsule din Linux. Revenirea este posibilă până la versiunea de capsulă %d; firmware-ul refuză orice mai vechi.",
         "Эта прошивка принимает капсулы из Linux. Откат возможен до версии капсулы %d; более старые прошивка отклоняет.", "Este firmware acepta cápsulas desde Linux. Se puede volver atrás hasta la versión de cápsula %d; el firmware rechaza cualquier versión anterior.",
         "Ce micrologiciel accepte les capsules depuis Linux. Le retour arrière est possible jusqu'à la version de capsule %d ; le micrologiciel refuse toute version plus ancienne."),
    "not published - use the F7 method": ("nicht veröffentlicht – F7-Methode verwenden", "nepublicat – folosește metoda F7", "не опубликовано – используйте способ F7", "no publicado – usa el método F7", "non publié – utilisez la méthode F7"),
    "This firmware does not publish an ESRT table, so capsules cannot be staged from Linux. Use the F7 method below.":
        ("Diese Firmware veröffentlicht keine ESRT-Tabelle, daher können Kapseln nicht aus Linux vorbereitet werden. Verwenden Sie die F7-Methode unten.", "Acest firmware nu publică un tabel ESRT, deci capsulele nu pot fi pregătite din Linux. Folosește metoda F7 de mai jos.",
         "Эта прошивка не публикует таблицу ESRT, поэтому капсулы нельзя подготовить из Linux. Используйте способ F7 ниже.", "Este firmware no publica una tabla ESRT, así que no se pueden preparar cápsulas desde Linux. Usa el método F7 de abajo.",
         "Ce micrologiciel ne publie pas de table ESRT : impossible de préparer des capsules depuis Linux. Utilisez la méthode F7 ci-dessous."),
    "EC driver qc71_laptop": ("EC-Treiber qc71_laptop", "Driver EC qc71_laptop", "Драйвер EC qc71_laptop", "Controlador EC qc71_laptop", "Pilote EC qc71_laptop"),
    "loaded - fans, charge limit, Fn lock, lightbar": ("geladen – Lüfter, Ladegrenze, Fn-Sperre, Leuchtleiste", "încărcat – ventilatoare, limită încărcare, Fn lock, bară luminoasă", "загружен – вентиляторы, предел заряда, Fn lock, световая полоса", "cargado – ventiladores, límite de carga, bloqueo Fn, barra de luz", "chargé – ventilateurs, limite de charge, verrouillage Fn, barre lumineuse"),
    "installed but not loaded - press Load EC driver": ("installiert, aber nicht geladen – „EC-Treiber laden“ drücken", "instalat dar neîncărcat – apasă Încarcă driverul EC", "установлен, но не загружен – нажмите «Загрузить драйвер EC»", "instalado pero no cargado – pulsa Cargar controlador EC", "installé mais non chargé – cliquez sur Charger le pilote EC"),
    "DKMS sources present but not built for %s - install the kernel headers and run: sudo dkms autoinstall": ("DKMS-Quellen vorhanden, aber nicht für %s gebaut – Kernel-Header installieren und ausführen: sudo dkms autoinstall", "Surse DKMS prezente dar neconstruite pentru %s – instalează headerele kernelului și rulează: sudo dkms autoinstall", "Исходники DKMS есть, но не собраны для %s – установите заголовки ядра и выполните: sudo dkms autoinstall", "Fuentes DKMS presentes pero sin compilar para %s – instala las cabeceras del kernel y ejecuta: sudo dkms autoinstall", "Sources DKMS présentes mais non compilées pour %s – installez les en-têtes du noyau et lancez : sudo dkms autoinstall"),
    "not installed - install the qc71-laptop-dkms package": ("nicht installiert – Paket qc71-laptop-dkms installieren", "neinstalat – instalează pachetul qc71-laptop-dkms", "не установлен – установите пакет qc71-laptop-dkms", "no instalado – instala el paquete qc71-laptop-dkms", "non installé – installez le paquet qc71-laptop-dkms"),
    "missing for %s (needed to build the driver)": ("fehlen für %s (zum Bauen des Treibers nötig)", "lipsesc pentru %s (necesare pentru compilarea driverului)", "отсутствуют для %s (нужны для сборки драйвера)", "faltan para %s (necesarias para compilar el controlador)", "absents pour %s (requis pour compiler le pilote)"),
    "not built for %s - rebuild it: sudo emerge --oneshot qc71-laptop-kmod": ("nicht für %s gebaut – neu bauen: sudo emerge --oneshot qc71-laptop-kmod", "neconstruit pentru %s – reconstruiește: sudo emerge --oneshot qc71-laptop-kmod", "не собран для %s – пересоберите: sudo emerge --oneshot qc71-laptop-kmod", "sin compilar para %s – recompílalo: sudo emerge --oneshot qc71-laptop-kmod", "non compilé pour %s – recompilez : sudo emerge --oneshot qc71-laptop-kmod"),
    "python-pyusb or the bundled ite8291r3-ctl is missing": ("python-pyusb oder das mitgelieferte ite8291r3-ctl fehlt", "lipsește python-pyusb sau ite8291r3-ctl inclus", "отсутствует python-pyusb или встроенный ite8291r3-ctl", "falta python-pyusb o el ite8291r3-ctl incluido", "python-pyusb ou ite8291r3-ctl fourni est absent"),
    "not found - %s": ("nicht gefunden – %s", "negăsit – %s", "не найден – %s", "no encontrado – %s", "introuvable – %s"),
    "No camera app installed (Package Installer: Snapshot on Flathub, or media-video/guvcview)": ("Keine Kamera-App installiert (Package Installer: Snapshot von Flathub oder media-video/guvcview)", "Nicio aplicație de cameră instalată (Package Installer: Snapshot de pe Flathub sau media-video/guvcview)", "Приложение камеры не установлено (Package Installer: Snapshot из Flathub или media-video/guvcview)", "No hay ninguna app de cámara instalada (Package Installer: Snapshot de Flathub o media-video/guvcview)", "Aucune appli caméra installée (Package Installer : Snapshot sur Flathub ou media-video/guvcview)"),
    "No camera app installed (try: sudo pacman -S kamoso)": ("Keine Kamera-App installiert (versuchen Sie: sudo pacman -S kamoso)", "Nicio aplicație de cameră instalată (încearcă: sudo pacman -S kamoso)", "Приложение камеры не установлено (попробуйте: sudo pacman -S kamoso)", "No hay ninguna app de cámara instalada (prueba: sudo pacman -S kamoso)", "Aucune appli caméra installée (essayez : sudo pacman -S kamoso)"),
    "Kernel headers": ("Kernel-Header", "Headere kernel", "Заголовки ядра", "Cabeceras del kernel", "En-têtes du noyau"),
    "missing for %s (needed by DKMS)": ("fehlen für %s (von DKMS benötigt)", "lipsesc pentru %s (necesare pentru DKMS)", "отсутствуют для %s (нужны для DKMS)", "faltan para %s (las necesita DKMS)", "absents pour %s (requis par DKMS)"),
    "present for %s": ("vorhanden für %s", "prezente pentru %s", "есть для %s", "presentes para %s", "présents pour %s"),
    "Keyboard controller": ("Tastatur-Controller", "Controler tastatură", "Контроллер клавиатуры", "Controlador del teclado", "Contrôleur du clavier"),
    "NVIDIA driver": ("NVIDIA-Treiber", "Driver NVIDIA", "Драйвер NVIDIA", "Controlador NVIDIA", "Pilote NVIDIA"),
    "not loaded": ("nicht geladen", "neîncărcat", "не загружен", "no cargado", "non chargé"),
    "not found": ("nicht gefunden", "negăsit", "не найден", "no encontrado", "introuvable"),
    "%s, %s at boot": ("%s, beim Booten %s", "%s, la boot %s", "%s, при загрузке %s", "%s, al arrancar %s", "%s, au démarrage %s"),
    "xmg-ccd service": ("Dienst xmg-ccd", "Serviciul xmg-ccd", "Служба xmg-ccd", "Servicio xmg-ccd", "Service xmg-ccd"),
    "not installed (sudo pacman -S fwupd)": ("nicht installiert (sudo pacman -S fwupd)", "neinstalat (sudo pacman -S fwupd)", "не установлен (sudo pacman -S fwupd)", "no instalado (sudo pacman -S fwupd)", "non installé (sudo pacman -S fwupd)"),
    "not installed (needed for BIOS backup)": ("nicht installiert (für die BIOS-Sicherung nötig)", "neinstalat (necesar pentru salvarea BIOS)", "не установлен (нужен для резервной копии BIOS)", "no instalado (necesario para la copia de la BIOS)", "non installé (requis pour la sauvegarde du BIOS)"),
    "Back up BIOS": ("BIOS sichern", "Salvează BIOS-ul", "Резервная копия BIOS", "Copia de la BIOS", "Sauvegarder le BIOS"),
    "Read the BIOS flash with flashrom and save it to ~/XMG-BIOS-backups? This only reads, nothing is written. It asks for the administrator password.":
        ("Den BIOS-Flash mit flashrom auslesen und in ~/XMG-BIOS-backups speichern? Es wird nur gelesen, nichts geschrieben. Das Administratorpasswort wird abgefragt.",
         "Citești memoria BIOS cu flashrom și o salvezi în ~/XMG-BIOS-backups? Doar citire, nu se scrie nimic. Se cere parola de administrator.",
         "Прочитать флеш-память BIOS через flashrom и сохранить в ~/XMG-BIOS-backups? Только чтение, ничего не записывается. Потребуется пароль администратора.",
         "¿Leer la flash de la BIOS con flashrom y guardarla en ~/XMG-BIOS-backups? Solo lee, no escribe nada. Pide la contraseña de administrador.",
         "Lire la mémoire flash du BIOS avec flashrom et l'enregistrer dans ~/XMG-BIOS-backups ? Lecture seule, rien n'est écrit. Le mot de passe administrateur est demandé."),
    "Reading the flash chip, this takes a minute…": ("Flash-Chip wird gelesen, das dauert eine Minute…", "Se citește cipul flash, durează un minut…", "Чтение флеш-памяти, это займёт минуту…", "Leyendo el chip flash, tarda un minuto…", "Lecture de la puce flash, cela prend une minute…"),
    "Backup saved": ("Sicherung gespeichert", "Copie salvată", "Копия сохранена", "Copia guardada", "Sauvegarde enregistrée"),
    "BIOS capsule": ("BIOS-Kapsel", "Capsulă BIOS", "Капсула BIOS", "Cápsula de BIOS", "Capsule BIOS"),
    "Install BIOS capsule": ("BIOS-Kapsel installieren", "Instalează capsula BIOS", "Установить капсулу BIOS", "Instalar cápsula de BIOS", "Installer la capsule BIOS"),
    "<b>%s</b><br>Current BIOS: %s": ("<b>%s</b><br>Aktuelles BIOS: %s", "<b>%s</b><br>BIOS curent: %s", "<b>%s</b><br>Текущий BIOS: %s", "<b>%s</b><br>BIOS actual: %s", "<b>%s</b><br>BIOS actuel : %s"),
    "The capsule is handed to fwupd and flashed by the firmware during the next restart. Do not switch off or unplug during that restart. A failed flash can make the laptop unbootable.":
        ("Die Kapsel wird an fwupd übergeben und beim nächsten Neustart von der Firmware geflasht. Während dieses Neustarts nicht ausschalten oder das Netzteil ziehen. Ein fehlgeschlagener Flash kann den Laptop unbootbar machen.",
         "Capsula este predată lui fwupd și scrisă de firmware la următoarea repornire. Nu opri și nu deconecta în timpul acelei reporniri. O scriere eșuată poate face laptopul să nu mai pornească.",
         "Капсула передаётся fwupd и прошивается при следующей перезагрузке. Не выключайте и не отключайте питание во время неё. Неудачная прошивка может сделать ноутбук незагружаемым.",
         "La cápsula se entrega a fwupd y el firmware la graba en el próximo reinicio. No apagues ni desenchufes durante ese reinicio. Una grabación fallida puede dejar el portátil sin arrancar.",
         "La capsule est confiée à fwupd et flashée par le micrologiciel au prochain redémarrage. N'éteignez pas et ne débranchez pas pendant ce redémarrage. Un flash raté peut rendre le portable non démarrable."),
    "This is an older version (roll back)": ("Dies ist eine ältere Version (Zurücksetzen)", "Aceasta este o versiune mai veche (revenire)", "Это более старая версия (откат)", "Es una versión anterior (revertir)", "C'est une version plus ancienne (rétrogradation)"),
    "The adapter is connected and the capsule is for board LAPQC71B": ("Das Netzteil ist angeschlossen und die Kapsel ist für Board LAPQC71B", "Alimentatorul este conectat și capsula este pentru placa LAPQC71B", "Адаптер подключён, и капсула для платы LAPQC71B", "El cargador está conectado y la cápsula es para la placa LAPQC71B", "L'adaptateur est branché et la capsule est pour la carte LAPQC71B"),
    "Stage update": ("Update vorbereiten", "Pregătește actualizarea", "Подготовить обновление", "Preparar actualización", "Préparer la mise à jour"),
    # ---- Linux integration ----
    "Things the BIOS and the stock setup leave undone on Linux for this laptop. Every change here can be undone from this page.":
        ("Was BIOS und Standardeinrichtung unter Linux für diesen Laptop offen lassen. Jede Änderung hier lässt sich auf dieser Seite rückgängig machen.", "Lucruri pe care BIOS-ul și configurarea standard le lasă nefăcute pe Linux pentru acest laptop. Orice modificare de aici poate fi anulată din această pagină.",
         "То, что BIOS и стандартная настройка не делают в Linux для этого ноутбука. Любое изменение здесь можно отменить на этой странице.", "Lo que la BIOS y la configuración de serie dejan sin hacer en Linux para este portátil. Todo cambio aquí se puede deshacer desde esta página.",
         "Ce que le BIOS et la configuration d'origine laissent de côté sous Linux pour ce portable. Chaque changement ici peut être annulé depuis cette page."),
    "Hotkeys": ("Sondertasten", "Taste rapide", "Горячие клавиши", "Teclas rápidas", "Raccourcis"),
    "Hotkeys %s": ("Sondertasten %s", "Taste rapide %s", "Горячие клавиши %s", "Teclas rápidas %s", "Raccourcis %s"),
    "Fn keyboard-light keys change the keyboard brightness, the performance button cycles Silent, Balanced, Performance, Overboost":
        ("Fn-Tastaturlichttasten ändern die Tastaturhelligkeit, die Leistungstaste wechselt zwischen Leise, Ausgewogen, Leistung, Overboost", "Tastele Fn pentru lumină schimbă luminozitatea tastaturii, butonul de performanță comută Silențios, Echilibrat, Performanță, Overboost",
         "Клавиши Fn подсветки меняют яркость клавиатуры, кнопка производительности переключает Тихий, Сбалансированный, Производительность, Овербуст", "Las teclas Fn de luz cambian el brillo del teclado, el botón de rendimiento alterna Silencioso, Equilibrado, Rendimiento, Overboost",
         "Les touches Fn d'éclairage changent la luminosité du clavier, le bouton performance alterne Silencieux, Équilibré, Performance, Overboost"),
    "The EC driver reports these keys, but nothing on Linux acts on them: KDE only knows single-colour keyboard lights. The background service handles them instead.":
        ("Der EC-Treiber meldet diese Tasten, aber unter Linux reagiert nichts darauf: KDE kennt nur einfarbige Tastaturbeleuchtung. Der Hintergrunddienst übernimmt sie.", "Driverul EC raportează aceste taste, dar nimic pe Linux nu reacționează: KDE cunoaște doar iluminare de o singură culoare. Serviciul de fundal le preia.",
         "Драйвер EC сообщает об этих клавишах, но в Linux на них ничего не реагирует: KDE знает только одноцветную подсветку. Их обрабатывает фоновая служба.", "El controlador EC informa de estas teclas, pero nada en Linux las usa: KDE solo conoce luces de teclado de un color. Las gestiona el servicio en segundo plano.",
         "Le pilote EC signale ces touches, mais rien sous Linux ne les gère : KDE ne connaît que l'éclairage monochrome. Le service d'arrière-plan s'en charge."),
    "NVIDIA GPU power-off when idle": ("NVIDIA-GPU im Leerlauf abschalten", "Oprirea GPU NVIDIA în repaus", "Отключение ГП NVIDIA в простое", "Apagar la GPU NVIDIA en reposo", "Extinction du GPU NVIDIA au repos"),
    "The RTX 2070 is a Turing GPU: its driver only powers it off completely when told to (NVreg_DynamicPowerManagement=0x02). This BIOS supports it (D3cold power resources on the GPU slot). Saves several watts on battery. Needs a restart.":
        ("Die RTX 2070 ist eine Turing-GPU: ihr Treiber schaltet sie nur ganz ab, wenn man es ihm sagt (NVreg_DynamicPowerManagement=0x02). Dieses BIOS unterstützt das (D3cold am GPU-Steckplatz). Spart mehrere Watt im Akkubetrieb. Braucht einen Neustart.",
         "RTX 2070 este un GPU Turing: driverul îl oprește complet doar la cerere (NVreg_DynamicPowerManagement=0x02). Acest BIOS suportă asta (D3cold pe slotul GPU). Economisește câțiva wați pe baterie. Necesită repornire.",
         "RTX 2070 — ГП поколения Turing: драйвер полностью отключает его только по указанию (NVreg_DynamicPowerManagement=0x02). Этот BIOS это поддерживает (D3cold на слоте ГП). Экономит несколько ватт от батареи. Нужна перезагрузка.",
         "La RTX 2070 es una GPU Turing: su controlador solo la apaga del todo si se le indica (NVreg_DynamicPowerManagement=0x02). Esta BIOS lo admite (D3cold en la ranura de la GPU). Ahorra varios vatios con batería. Requiere reiniciar.",
         "La RTX 2070 est un GPU Turing : son pilote ne l'éteint complètement que si on le lui demande (NVreg_DynamicPowerManagement=0x02). Ce BIOS le permet (D3cold sur le slot GPU). Économise plusieurs watts sur batterie. Redémarrage nécessaire."),
    "Turn on": ("Einschalten", "Pornește", "Включить", "Activar", "Activer"),
    "PCIe power saving (ASPM)": ("PCIe-Energiesparen (ASPM)", "Economisire energie PCIe (ASPM)", "Энергосбережение PCIe (ASPM)", "Ahorro de energía PCIe (ASPM)", "Économie d'énergie PCIe (ASPM)"),
    "ASPM policy: %s": ("ASPM-Richtlinie: %s", "Politică ASPM: %s", "Политика ASPM: %s", "Política ASPM: %s", "Politique ASPM : %s"),
    "Policy": ("Richtlinie", "Politică", "Политика", "Política", "Politique"),
    "powersupersave saves the most (L1 substates on NVMe and Wi-Fi). If a device misbehaves, go back to default.":
        ("powersupersave spart am meisten (L1-Unterzustände bei NVMe und WLAN). Wenn ein Gerät Probleme macht, zurück zu default.", "powersupersave economisește cel mai mult (substări L1 pe NVMe și Wi-Fi). Dacă un dispozitiv se poartă ciudat, revino la default.",
         "powersupersave экономит больше всего (подсостояния L1 на NVMe и Wi-Fi). Если устройство работает плохо, вернитесь к default.", "powersupersave ahorra más (subestados L1 en NVMe y Wi-Fi). Si un dispositivo falla, vuelve a default.",
         "powersupersave économise le plus (sous-états L1 sur NVMe et Wi-Fi). Si un périphérique se comporte mal, revenez à default."),
    "BIOS settings for Linux": ("BIOS-Einstellungen für Linux", "Setări BIOS pentru Linux", "Настройки BIOS для Linux", "Ajustes de BIOS para Linux", "Réglages du BIOS pour Linux"),
    "Read from the live BIOS (version 0158) - nothing is written. Hidden settings are changed with setup_var.efi from a UEFI shell, no flashing; Load defaults in the BIOS undoes it.":
        ("Aus dem laufenden BIOS gelesen (Version 0158) – nichts wird geschrieben. Versteckte Einstellungen werden mit setup_var.efi aus einer UEFI-Shell geändert, ohne Flashen; „Load defaults“ im BIOS macht es rückgängig.",
         "Citit din BIOS-ul activ (versiunea 0158) – nu se scrie nimic. Setările ascunse se schimbă cu setup_var.efi dintr-un shell UEFI, fără flash; Load defaults în BIOS anulează.",
         "Прочитано из текущего BIOS (версия 0158) – ничего не записывается. Скрытые настройки меняются через setup_var.efi из оболочки UEFI, без прошивки; Load defaults в BIOS всё отменяет.",
         "Leído de la BIOS en uso (versión 0158) – no se escribe nada. Los ajustes ocultos se cambian con setup_var.efi desde un shell UEFI, sin grabar; Load defaults en la BIOS lo deshace.",
         "Lu depuis le BIOS actif (version 0158) – rien n'est écrit. Les réglages cachés se changent avec setup_var.efi depuis un shell UEFI, sans flash ; Load defaults dans le BIOS annule."),
    "Read BIOS settings": ("BIOS-Einstellungen lesen", "Citește setările BIOS", "Прочитать настройки BIOS", "Leer ajustes de la BIOS", "Lire les réglages du BIOS"),
    "For Linux": ("Für Linux", "Pentru Linux", "Для Linux", "Para Linux", "Pour Linux"),
    "Setting": ("Einstellung", "Setare", "Параметр", "Ajuste", "Réglage"),
    "Copy commands": ("Befehle kopieren", "Copiază comenzile", "Копировать команды", "Copiar comandos", "Copier les commandes"),
    "Copied": ("Kopiert", "Copiat", "Скопировано", "Copiado", "Copié"),
    "Kernel": ("Kernel", "Kernel", "Ядро", "Kernel", "Noyau"),
    "No NVIDIA GPU found.": ("Keine NVIDIA-GPU gefunden.", "Niciun GPU NVIDIA găsit.", "ГП NVIDIA не найден.", "No se encontró ninguna GPU NVIDIA.", "Aucun GPU NVIDIA trouvé."),
    "GPU now: %s  |  driver power mode: %s  |  set up by this app: %s%s": ("GPU jetzt: %s  |  Treiber-Energiemodus: %s  |  von dieser App eingerichtet: %s%s", "GPU acum: %s  |  mod energie driver: %s  |  configurat de această aplicație: %s%s", "ГП сейчас: %s  |  режим питания драйвера: %s  |  настроено этим приложением: %s%s", "GPU ahora: %s  |  modo de energía del controlador: %s  |  configurado por esta app: %s%s", "GPU maintenant : %s  |  mode d'énergie du pilote : %s  |  configuré par cette appli : %s%s"),
    "powered off": ("ausgeschaltet", "oprit", "выключен", "apagada", "éteint"),
    "Linux controls PCIe link power saving.": ("Linux steuert das PCIe-Link-Energiesparen.", "Linux controlează economisirea energiei pe legătura PCIe.", "Энергосбережением канала PCIe управляет Linux.", "Linux controla el ahorro de energía del enlace PCIe.", "Linux contrôle l'économie d'énergie des liens PCIe."),
    "The BIOS keeps control of PCIe link power saving (Native ASPM is off), so Linux cannot change it. Turn Native ASPM on (see BIOS settings below) to use this.":
        ("Das BIOS behält die Kontrolle über das PCIe-Energiesparen (Native ASPM ist aus), daher kann Linux es nicht ändern. Schalten Sie Native ASPM ein (siehe BIOS-Einstellungen unten).", "BIOS-ul păstrează controlul economisirii energiei PCIe (Native ASPM este oprit), deci Linux nu o poate schimba. Pornește Native ASPM (vezi setările BIOS de mai jos).",
         "BIOS сам управляет энергосбережением PCIe (Native ASPM выключен), и Linux не может его менять. Включите Native ASPM (см. настройки BIOS ниже).", "La BIOS mantiene el control del ahorro de energía PCIe (Native ASPM está desactivado), así que Linux no puede cambiarlo. Activa Native ASPM (ver ajustes de BIOS abajo).",
         "Le BIOS garde le contrôle de l'économie d'énergie PCIe (Native ASPM désactivé) : Linux ne peut pas la modifier. Activez Native ASPM (voir réglages du BIOS ci-dessous)."),
    "Kernel %s  |  NVIDIA DRM modesetting: %s  |  sleep modes: %s  |  EC driver: %s": ("Kernel %s  |  NVIDIA-DRM-Modesetting: %s  |  Schlafmodi: %s  |  EC-Treiber: %s", "Kernel %s  |  NVIDIA DRM modesetting: %s  |  moduri de repaus: %s  |  driver EC: %s", "Ядро %s  |  NVIDIA DRM modesetting: %s  |  режимы сна: %s  |  драйвер EC: %s", "Kernel %s  |  NVIDIA DRM modesetting: %s  |  modos de suspensión: %s  |  controlador EC: %s", "Noyau %s  |  NVIDIA DRM modesetting : %s  |  modes de veille : %s  |  pilote EC : %s"),
    "NVIDIA power-off": ("NVIDIA-Abschaltung", "Oprire NVIDIA", "Отключение NVIDIA", "Apagado de NVIDIA", "Extinction NVIDIA"),
    "NVIDIA power-off %s": ("NVIDIA-Abschaltung %s", "Oprire NVIDIA %s", "Отключение NVIDIA %s", "Apagado de NVIDIA %s", "Extinction NVIDIA %s"),
    "Turn on runtime power-off for the NVIDIA GPU? This writes a driver option and udev rules and rebuilds the initramfs (about a minute). It takes effect after a restart.":
        ("Laufzeit-Abschaltung für die NVIDIA-GPU einschalten? Dabei werden eine Treiberoption und udev-Regeln geschrieben und das initramfs neu gebaut (etwa eine Minute). Wirkt nach einem Neustart.",
         "Pornești oprirea la rulare pentru GPU-ul NVIDIA? Se scriu o opțiune de driver și reguli udev și se reconstruiește initramfs (cam un minut). Intră în vigoare după repornire.",
         "Включить отключение ГП NVIDIA во время работы? Будут записаны параметр драйвера и правила udev, initramfs пересоберётся (около минуты). Сработает после перезагрузки.",
         "¿Activar el apagado en tiempo de ejecución de la GPU NVIDIA? Se escriben una opción del controlador y reglas udev y se reconstruye el initramfs (un minuto). Surte efecto tras reiniciar.",
         "Activer l'extinction à l'exécution du GPU NVIDIA ? Une option de pilote et des règles udev sont écrites et l'initramfs reconstruit (environ une minute). Effectif après un redémarrage."),
    "Setting up NVIDIA power management, rebuilding the initramfs…": ("NVIDIA-Energieverwaltung wird eingerichtet, initramfs wird neu gebaut…", "Se configurează gestionarea energiei NVIDIA, se reconstruiește initramfs…", "Настройка управления питанием NVIDIA, пересборка initramfs…", "Configurando la gestión de energía de NVIDIA, reconstruyendo el initramfs…", "Configuration de la gestion d'énergie NVIDIA, reconstruction de l'initramfs…"),
    " - restart to apply": (" – zum Übernehmen neu starten", " – repornește pentru aplicare", " – перезагрузите для применения", " – reinicia para aplicar", " – redémarrez pour appliquer"),
    "Could not read the BIOS settings": ("BIOS-Einstellungen konnten nicht gelesen werden", "Setările BIOS nu au putut fi citite", "Не удалось прочитать настройки BIOS", "No se pudieron leer los ajustes de la BIOS", "Impossible de lire les réglages du BIOS"),
    "your choice": ("Ihre Wahl", "alegerea ta", "на ваш выбор", "tu elección", "à vous de choisir"),
    "Everything is already set the way Linux works best.": ("Alles ist bereits so eingestellt, wie Linux am besten läuft.", "Totul este deja setat cum funcționează Linux cel mai bine.", "Всё уже настроено оптимально для Linux.", "Todo está ya configurado como mejor funciona Linux.", "Tout est déjà réglé au mieux pour Linux."),
    "BIOS settings read": ("BIOS-Einstellungen gelesen", "Setări BIOS citite", "Настройки BIOS прочитаны", "Ajustes de la BIOS leídos", "Réglages du BIOS lus"),
    # ---- errors from the helper (shown in the status bar) ----
    "no USB camera found": ("keine USB-Kamera gefunden", "nicio cameră USB găsită", "USB-камера не найдена", "no se encontró ninguna cámara USB", "aucune caméra USB trouvée"),
    "no touchpad found": ("kein Touchpad gefunden", "niciun touchpad găsit", "тачпад не найден", "no se encontró ningún touchpad", "aucun pavé tactile trouvé"),
}

_lang = "en"
_pat = None


def from_locale():
    for v in (os.environ.get("LC_ALL"), os.environ.get("LC_MESSAGES"), os.environ.get("LANG"), (locale.getlocale()[0] or "")):
        if v:
            code = v.split("_")[0].split(".")[0].lower()
            if code in dict(LANGUAGES):
                return code
    return "en"


def set_language(code):
    global _lang, _pat
    _lang = code if code in dict(LANGUAGES) else "en"
    _pat = None


def language():
    return _lang


_SPEC = re.compile(r"%(?:\([a-z_]+\))?[-+ 0#]*\d*(?:\.\d+)?[sdfixX%]")


def _patterns():
    global _pat
    if _pat is None:
        _pat = []
        if _lang != "en":
            i = ORDER.index(_lang)
            for k, v in T.items():
                if "%" not in k:
                    continue
                parts = _SPEC.split(k)
                specs = _SPEC.findall(k)
                if all(s == "%%" for s in specs):
                    continue
                rx, n = "", 0
                for j, p in enumerate(parts):
                    rx += re.escape(p)
                    if j < len(specs):
                        if specs[j] == "%%":
                            rx += "%"
                        else:
                            rx += "(.*?)"
                            n += 1
                _pat.append((re.compile("^" + rx + "$", re.S), v[i], [s for s in specs if s != "%%"]))
    return _pat


def _(text):
    """the translation of an English text (exact, or a % pattern with its values filled in)"""
    if _lang == "en" or not isinstance(text, str) or not text:
        return text
    i = ORDER.index(_lang)
    hit = T.get(text)
    if hit:
        return hit[i]
    lead = len(text) - len(text.lstrip("\n"))
    if lead and T.get(text.lstrip("\n")):
        return text[:lead] + T[text.lstrip("\n")][i]
    if "\n" in text:                          # several lines: each translated on its own
        lines = text.split("\n")
        out = [_(ln) for ln in lines]
        if out != lines:
            return "\n".join(out)
    for rx, tr, specs in _patterns():
        m = rx.match(text)
        if m:
            vals = [_(g) for g in m.groups()]
            res, k = "", 0
            for j, p in enumerate(_SPEC.split(tr)):
                res += p
                specs_tr = _SPEC.findall(tr)
                if j < len(specs_tr):
                    if specs_tr[j] == "%%":
                        res += "%"
                    else:
                        res += vals[k] if k < len(vals) else ""
                        k += 1
            return res
    return text


def _tr_args(args):
    return tuple(_(a) if isinstance(a, str) else ([_(x) for x in a] if isinstance(a, list) and all(isinstance(x, str) for x in a) else a)
                 for a in args)


def _subclass(cls):
    def __init__(self, *a, **k):
        cls.__init__(self, *_tr_args(a), **k)
    return type(cls.__name__, (cls,), {"__init__": __init__})


def _patch(cls, name):
    orig = getattr(cls, name)

    def wrapper(self, *a, **k):
        return orig(self, *_tr_args(a), **k)
    setattr(cls, name, wrapper)


def _patch_static(cls, name):
    orig = getattr(cls, name)

    def wrapper(*a, **k):
        return orig(*_tr_args(a), **k)
    setattr(cls, name, staticmethod(wrapper))


def install(ns):
    """translate the Qt widgets of a module (its namespace ns) from now on"""
    from PyQt6 import QtWidgets
    if _lang == "en":
        return
    for name in ("QLabel", "QPushButton", "QCheckBox", "QRadioButton", "QGroupBox", "QListWidgetItem"):
        if name in ns:
            ns[name] = _subclass(getattr(QtWidgets, name))
    for cls, names in ((QtWidgets.QLabel, ("setText",)), (QtWidgets.QAbstractButton, ("setText",)),
                       (QtWidgets.QWidget, ("setToolTip", "setWindowTitle")), (QtWidgets.QGroupBox, ("setTitle",)),
                       (QtWidgets.QLineEdit, ("setPlaceholderText",)), (QtWidgets.QStatusBar, ("showMessage",)),
                       (QtWidgets.QListWidgetItem, ("setText", "setToolTip")), (QtWidgets.QTabWidget, ("addTab", "setTabText", "insertTab")),
                       (QtWidgets.QTableWidget, ("setHorizontalHeaderLabels",))):
        for n in names:
            _patch(cls, n)
    for n in ("question", "information", "warning", "critical"):
        _patch_static(QtWidgets.QMessageBox, n)
    _patch_static(QtWidgets.QInputDialog, "getText")
    _patch_static(QtWidgets.QFileDialog, "getOpenFileName")
