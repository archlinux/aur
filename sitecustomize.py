# Shipped by longcap-code-rocm-git. Applied at interpreter startup so every
# process — including vLLM's spawned EngineCore workers — gets the Triton
# 3.9 make_block_ptr compatibility shim before any FLA kernel is imported.
# The shim is a no-op on Triton versions that still provide block pointers.
try:
    import triton_block_ptr_compat  # noqa: F401
except Exception:
    pass
