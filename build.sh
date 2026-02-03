#!/bin/bash
# Build script for ARM64 assembly on macOS (Apple Silicon)

set -e

cd "$(dirname "$0")"

echo "Assembling ARM64 assembly files..."

# Assemble each file to object file
for asm_file in assembly/*.s; do
    obj_file="${asm_file%.s}.o"
    echo "  $asm_file -> $obj_file"
    as -o "$obj_file" "$asm_file"
done

echo "Linking into shared library..."

# Link all object files into a shared library
clang -shared -o libexamples.dylib assembly/*.o

echo "Build complete: libexamples.dylib"
echo ""
echo "Functions exported:"
nm -g libexamples.dylib | grep " T _"
