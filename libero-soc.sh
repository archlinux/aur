# Libero SoC environment (installed by the libero-soc package)
export LIBERO_ROOT="@PREFIX@"
case ":$PATH:" in
  *":@PREFIX@/Libero_SoC/Designer/bin:"*) ;;
  *) export PATH="@PREFIX@/Libero_SoC/Designer/bin:@PREFIX@/Libero_SoC/Synplify_Pro/bin:@PREFIX@/Program_Debug/bin:@PREFIX@/Libero_SoC/QuestaSim_Pro/bin:$PATH" ;;
esac
# License served by the local lmgrd (libero-lmgrd.service).  Override in ~/.profile for a remote
# license server (port@host).
: "${LM_LICENSE_FILE:=1702@localhost}"
: "${SNPSLMD_LICENSE_FILE:=1702@localhost}"
# QuestaSim (Siemens licensing, served by saltd/mgcld through the same lmgrd) reads
# SALT_LICENSE_SERVER; without it vsim exits with "Invalid license environment".
: "${SALT_LICENSE_SERVER:=$LM_LICENSE_FILE}"
export LM_LICENSE_FILE SNPSLMD_LICENSE_FILE SALT_LICENSE_SERVER
