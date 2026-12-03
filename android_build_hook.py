"""Make libpython symbols visible to Android's standard-library extensions."""

from pathlib import Path
from struct import Struct


def mark_global(library):
    data = bytearray(library.read_bytes())
    if data[:4] != b"\x7fELF" or data[5] != 1:
        raise ValueError(f"Expected a little-endian ELF library: {library}")

    # Read ELF header offsets for the program table and locate PT_DYNAMIC.
    if data[4] == 2:
        program_offset = Struct("<Q").unpack_from(data, 32)[0]
        entry_size, entry_count = Struct("<HH").unpack_from(data, 54)
        offset_field, size_field, word = 8, 32, Struct("<Q")
    elif data[4] == 1:
        program_offset = Struct("<I").unpack_from(data, 28)[0]
        entry_size, entry_count = Struct("<HH").unpack_from(data, 42)
        offset_field, size_field, word = 4, 16, Struct("<I")
    else:
        raise ValueError(f"Unsupported ELF class: {library}")

    for index in range(entry_count):
        entry = program_offset + index * entry_size
        if Struct("<I").unpack_from(data, entry)[0] != 2:  # PT_DYNAMIC
            continue
        start = word.unpack_from(data, entry + offset_field)[0]
        size = word.unpack_from(data, entry + size_field)[0]
        for tag_offset in range(start, start + size, 2 * word.size):
            if word.unpack_from(data, tag_offset)[0] == 0x6FFFFFFB:  # DT_FLAGS_1
                flags_offset = tag_offset + word.size
                flags = word.unpack_from(data, flags_offset)[0]
                word.pack_into(data, flags_offset, flags | 0x2)  # DF_1_GLOBAL
                library.write_bytes(data)
                return
    raise ValueError(f"No DT_FLAGS_1 entry in {library}")


def before_apk_build(toolchain):
    # CPython 3.12's Android extensions leave Python API symbols unresolved.
    # Android's linker needs libpython in the global group to resolve them.
    for arch in toolchain.args.arch:
        mark_global(Path("libs") / arch / "libpython3.12.so")
