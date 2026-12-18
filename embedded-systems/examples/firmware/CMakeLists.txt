cmake_minimum_required(VERSION 3.13)
include("$ENV{PICO_SDK_PATH}/external/pico_sdk_import.cmake")
project(embedded_course C CXX ASM)
set(CMAKE_C_STANDARD 11)
set(CMAKE_CXX_STANDARD 17)
pico_sdk_init()

if(NOT PICO_BOARD STREQUAL "pico")
    message(FATAL_ERROR "These examples use the original Raspberry Pi Pico pinout. Set PICO_BOARD=pico.")
endif()

add_executable(embedded_blink blink.c)
target_link_libraries(embedded_blink PRIVATE pico_stdlib)
pico_add_extra_outputs(embedded_blink)

add_executable(embedded_logger main.c)
target_link_libraries(embedded_logger PRIVATE pico_stdlib hardware_adc hardware_uart)
target_compile_options(embedded_logger PRIVATE -Wall -Wextra)
pico_add_extra_outputs(embedded_logger)
