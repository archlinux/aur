/* SPDX-License-Identifier: GPL-2.0-only */
/*
 * devm_kmalloc_obj() and its siblings, for hosts older than Linux 7.4.
 *
 * The Linux 7.4 mt76 sources allocate with devm_kmalloc_obj(),
 * devm_kzalloc_obj() and the _objs array forms. Kbuild force-includes this
 * header only when the host's devres.h lacks them, so a host that has the
 * real macros never sees these. Each one maps to the long-standing devm_*
 * call it expands to upstream: a typed pointer, GFP_KERNEL unless a flag is
 * passed, and an overflow-checked size for the array forms.
 */
#ifndef MT76_COMPAT_DEVM_OBJ_H
#define MT76_COMPAT_DEVM_OBJ_H

#include <linux/device.h>
#include <linux/gfp.h>

#define __mt76_compat_gfp(unused, gfp, ...) gfp
#define mt76_compat_gfp(...) __mt76_compat_gfp(, ##__VA_ARGS__, GFP_KERNEL)

#define devm_kmalloc_obj(DEV, VAR_OR_TYPE, ...)					\
	((typeof(VAR_OR_TYPE) *)devm_kmalloc(DEV, sizeof(typeof(VAR_OR_TYPE)),	\
					     mt76_compat_gfp(__VA_ARGS__)))

#define devm_kzalloc_obj(DEV, VAR_OR_TYPE, ...)					\
	((typeof(VAR_OR_TYPE) *)devm_kzalloc(DEV, sizeof(typeof(VAR_OR_TYPE)),	\
					     mt76_compat_gfp(__VA_ARGS__)))

#define devm_kmalloc_objs(DEV, VAR_OR_TYPE, COUNT, ...)				\
	((typeof(VAR_OR_TYPE) *)devm_kmalloc_array(DEV, COUNT,			\
						   sizeof(typeof(VAR_OR_TYPE)),	\
						   mt76_compat_gfp(__VA_ARGS__)))

#define devm_kzalloc_objs(DEV, VAR_OR_TYPE, COUNT, ...)				\
	((typeof(VAR_OR_TYPE) *)devm_kcalloc(DEV, COUNT,			\
					     sizeof(typeof(VAR_OR_TYPE)),	\
					     mt76_compat_gfp(__VA_ARGS__)))

#endif /* MT76_COMPAT_DEVM_OBJ_H */
