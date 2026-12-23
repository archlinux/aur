if(SOX_ape_FOUND)
    set(MACLIB_DIR "${MAC_SDK_ROOT}/Source/MACLib")
    set(MACSHARED_DIR "${MAC_SDK_ROOT}/Source/Shared")

    file(GLOB MAC_SDK_SOURCES CONFIGURE_DEPENDS
        "${MACLIB_DIR}/*.cpp"
        "${MACLIB_DIR}/Old/*.cpp"
        "${MACSHARED_DIR}/*.cpp"
    )

    # Exclude the Windows-only implementation.
    list(REMOVE_ITEM MAC_SDK_SOURCES
        "${MACSHARED_DIR}/WinFileIO.cpp"
        "${MACLIB_DIR}/MD5.cpp"
    )

    # Select optimized implementations for the target architecture.
    if(CMAKE_SYSTEM_PROCESSOR MATCHES "^(x86_64|AMD64)$")
        list(REMOVE_ITEM MAC_SDK_SOURCES
            "${MACLIB_DIR}/NNFilterAltiVec.cpp"
            "${MACLIB_DIR}/NNFilterNeon.cpp"
            "${MACLIB_DIR}/NNFilterRVV.cpp"
        )
    elseif(CMAKE_SYSTEM_PROCESSOR MATCHES "^(aarch64|arm64)$")
        list(REMOVE_ITEM MAC_SDK_SOURCES
            "${MACLIB_DIR}/NNFilterAltiVec.cpp"
            "${MACLIB_DIR}/NNFilterAVX2.cpp"
            "${MACLIB_DIR}/NNFilterAVX512.cpp"
            "${MACLIB_DIR}/NNFilterSSE2.cpp"
            "${MACLIB_DIR}/NNFilterSSE4.1.cpp"
            "${MACLIB_DIR}/NNFilterRVV.cpp"
        )
    else()
        message(FATAL_ERROR
            "Unsupported Monkey's Audio architecture: ${CMAKE_SYSTEM_PROCESSOR}"
        )
    endif()

    target_sources(libsox_ng2_objects PRIVATE
        ${MAC_SDK_SOURCES}
    )

    target_include_directories(libsox_ng2_objects BEFORE PRIVATE
        "${MACSHARED_DIR}"
        "${MAC_SDK_ROOT}/Shared"
        "${MAC_SDK_ROOT}/Source/MAC"
        "${MACLIB_DIR}"
        "${MACLIB_DIR}/Old"
    )

    find_package(Threads REQUIRED)
    target_link_libraries(libsox_ng2_objects PRIVATE Threads::Threads)
endif()
