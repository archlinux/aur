obj-m += mt76.o
obj-m += mt76-connac-lib.o
obj-m += mt792x-lib.o
obj-m += mt7921/
obj-m += mt7925/

mt76-y := \
	mmio.o util.o trace.o dma.o mac80211.o debugfs.o eeprom.o \
	tx.o agg-rx.o mcu.o wed.o scan.o channel.o pci.o

mt76-$(CONFIG_NL80211_TESTMODE) += testmode.o

mt76-connac-lib-y := mt76_connac_mcu.o mt76_connac_mac.o mt76_connac3_mac.o

mt792x-lib-y := mt792x_core.o mt792x_mac.o mt792x_trace.o \
		mt792x_debugfs.o mt792x_dma.o mt792x_acpi_sar.o

# Use compat stub for airoha_offload.h on kernels < 6.19
subdir-ccflags-y += $(if $(wildcard $(srctree)/include/linux/soc/airoha/airoha_offload.h),,-I$(src)/compat/include)

# Build the NAN code as stubs on hosts whose cfg80211 predates the NAN data
# interface type (Linux 7.1). Test the symbol, not the version, so a distro
# kernel that backported it keeps full NAN support.
subdir-ccflags-y += $(if $(shell grep -qs NL80211_IFTYPE_NAN_DATA $(srctree)/include/uapi/linux/nl80211.h && echo y),,-DMT76_NO_NAN)

# mac80211 helpers that arrived in Linux 7.2 and that the 7.3 sources call.
subdir-ccflags-y += $(if $(shell grep -qs ieee80211_txq_aql_pending $(srctree)/include/net/mac80211.h && echo y),,-DMT76_NO_AQL_PENDING)
subdir-ccflags-y += $(if $(shell grep -qs ieee80211_nan_cluster_joined $(srctree)/include/net/mac80211.h && echo y),,-DMT76_NO_NAN_CLUSTER_JOINED)

# Linux 7.4 changed ieee80211_rx_list() to take a link station and dropped the
# link fields from the rx status the 7.3 sources filled in. The probe matches the
# old prototype, so a host that has the new one keeps the 7.4 code path.
subdir-ccflags-y += $(if $(shell grep -qs 'void ieee80211_rx_list.struct ieee80211_hw .hw, struct ieee80211_sta' $(srctree)/include/net/mac80211.h && echo y),-DMT76_OLD_RX_API,)

# The 7.4 sources allocate with devm_kmalloc_obj() and friends. Hosts whose
# devres.h lacks them get the equivalent macros from the compat header.
subdir-ccflags-y += $(if $(shell grep -qs devm_kzalloc_obj $(srctree)/include/linux/device/devres.h && echo y),,-include $(src)/compat/include/mt76-devm-obj.h)

CFLAGS_trace.o := -I$(src)
CFLAGS_mt792x_trace.o := -I$(src)
