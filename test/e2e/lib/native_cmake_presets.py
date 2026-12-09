"""End-to-end tests for native CMake presets."""

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import yaml


FIXTURE = Path(__file__).resolve().parent.parent / "data" / "native-cmake-presets"
CONFIGURE = ("--preset", "configure-firmware", "-DCMAKE_EXPORT_COMPILE_COMMANDS=ON")
BUILD = ("--build", "--preset", "build-debug")
BINARY = Path("native builds") / "configure-firmware"
IMAGE = Path("Debug") / "firmware.elf"


def _run(root, *command, succeeds=True):
    process = subprocess.run(
        command, cwd=root, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace", check=False,
    )
    assert (process.returncode == 0) == succeeds, (
        f"{command} in {root} exited {process.returncode}\n{process.stdout}"
    )
    return process.stdout


def _copy_fixture(root, name):
    return shutil.copytree(FIXTURE, Path(root) / name)


def _cmake_cache(native):
    cache = (native / BINARY / "CMakeCache.txt").read_text(encoding="utf-8")
    return dict(re.findall(r"^(\w+):\w+=(.*)$", cache, re.MULTILINE))


def _cmake_compiler(native):
    compiler_file, = (native / BINARY / "CMakeFiles").glob("*/CMakeCCompiler.cmake")
    match = re.search(r'set\(CMAKE_C_COMPILER "([^"]+)"\)', compiler_file.read_text(encoding="utf-8"))
    assert match, compiler_file
    return Path(match[1])


def install_cortex_device_pack():
    _run(FIXTURE, "cpackget", "add", "ARM::Cortex_DFP", "--agree-embedded-license", "--no-dependencies")


def compare_native_preset_builds():
    with tempfile.TemporaryDirectory(prefix="cmsis presets ") as temp:
        direct = _copy_fixture(temp, "direct") / "native"
        toolbox = _copy_fixture(temp, "toolbox")
        _run(direct, "cmake", *CONFIGURE)
        _run(direct, "cmake", *BUILD)
        native = toolbox / "native"
        binary = native / BINARY
        metadata = toolbox / "out/native/ARMCM0/native+ARMCM0.cbuild.yml"
        _run(toolbox, "cbuild", "setup", "solution.csolution.yml", "--active", "ARMCM0")
        compile_commands = json.loads((binary / "compile_commands.json").read_text(encoding="utf-8"))
        assert any(
            (Path(entry["directory"]) / entry["file"]).samefile(native / "main.c")
            for entry in compile_commands
        )
        setup_build = yaml.safe_load(metadata.read_text(encoding="utf-8"))["build"]
        sources = [
            metadata.parent / entry["file"]
            for group in setup_build.get("groups", [])
            if group["group"] == "CMake Sources"
            for entry in group["files"]
        ]
        assert any(source.samefile(native / "main.c") for source in sources), setup_build
        assert not (binary / IMAGE).exists()

        output = _run(
            toolbox, "cbuild", "solution.csolution.yml", "--active", "ARMCM0", "--verbose",
        )

        commands = []
        for line in output.splitlines():
            if " --preset " not in line:
                continue
            working_dir, _, command = line.partition(" && ")
            cwd_match = re.search(r'\bcd (?:/D )?(.+)$', working_dir)
            assert cwd_match, line
            assert Path(cwd_match[1].strip("\"'")).samefile(native), line
            match = re.search(r'\bcmake(?:\.exe)?"? (.+)$', command, re.IGNORECASE)
            assert match, line
            commands.append(tuple(match[1].strip().rstrip('"').split()))
        assert commands == [CONFIGURE, BUILD], output

        direct_cache = _cmake_cache(direct)
        toolbox_cache = _cmake_cache(native)
        for source, cache in ((direct, direct_cache), (native, toolbox_cache)):
            assert cache["CMAKE_GENERATOR"] == "Ninja Multi-Config"
            assert Path(cache["CMAKE_HOME_DIRECTORY"]).samefile(source)
            assert Path(cache["CMAKE_TOOLCHAIN_FILE"]).samefile(source / "arm-gcc.cmake")
            assert (source / BINARY / IMAGE).read_bytes().startswith(b"\x7fELF")
        compiler = _cmake_compiler(native)
        assert "arm-none-eabi-gcc" in compiler.name
        assert compiler.samefile(_cmake_compiler(direct))
        assert sorted(toolbox.rglob("firmware.elf")) == [native / BINARY / IMAGE]
        build = yaml.safe_load(metadata.read_text(encoding="utf-8"))["build"]
        assert build["cmake"]["preset"] == {
            "configure": "configure-firmware",
            "build": "build-debug",
            "binary-dir": f"../../../native/{BINARY.as_posix()}",
        }
        assert any(
            entry["type"] == "elf" and entry["file"] == f"../../../native/{(BINARY / IMAGE).as_posix()}"
            for entry in build["output"]
        )
        run = toolbox / "out/solution+ARMCM0.cbuild-run.yml"
        run_outputs = yaml.safe_load(run.read_text(encoding="utf-8"))["cbuild-run"]["output"]
        image, = (entry["file"] for entry in run_outputs if entry["type"] == "elf" and entry["project"] == "native")
        assert (run.parent / image).samefile(binary / IMAGE)
        clean_output = _run(toolbox, "cbuild", "solution.csolution.yml", "--active", "ARMCM0", "--clean")
        assert not (binary / IMAGE).exists(), clean_output
        assert (binary / "CMakeCache.txt").is_file()


def check_legacy_native_build():
    with tempfile.TemporaryDirectory(prefix="cmsis-legacy-") as temp:
        root = _copy_fixture(temp, "legacy")
        output = _run(root, "cbuild", "legacy.csolution.yml", "--verbose")
        assert "-DENABLE_LEGACY=ON" in output
        assert "--target legacy-image" in output
        assert (root / "out/legacy/ARMCM0/legacy.bin").is_file()


def check_preset_selection():
    with tempfile.TemporaryDirectory(prefix="cmsis-preset-selection-") as temp:
        root = _copy_fixture(temp, "selection")
        solution = root / "solution.csolution.yml"
        original = solution.read_text(encoding="utf-8")
        cases = (
            (original.replace("          build: build-debug\n", ""), "requires both"),
            (original.replace("        preset:\n", "        configure: [--preset=other]\n        preset:\n"),
             "conflicts with preset mode"),
            (original.replace("configure: configure-firmware", "configure: other"), "refers to configure preset"),
            (original.replace("        images:\n          - image: Debug/firmware.elf\n            type: elf\n", ""),
             "multi-config CMake presets require explicit 'cmake.images'"),
        )
        included = root / "native/presets/firmware.json"
        presets = json.loads(included.read_text(encoding="utf-8"))
        presets["configurePresets"].append({"name": "other", "inherits": "base"})
        included.write_text(json.dumps(presets), encoding="utf-8")
        for content, expected in cases:
            solution.write_text(content, encoding="utf-8")
            output = _run(root, "csolution", "convert", solution.name, "--no-check-schema", succeeds=False)
            assert expected in output, output

        solution.write_text(original, encoding="utf-8")
        del presets["configurePresets"][0]["binaryDir"]
        included.write_text(json.dumps(presets), encoding="utf-8")
        output = _run(root, "csolution", "convert", solution.name, succeeds=False)
        assert "cannot resolve binaryDir" in output, output


def check_shared_preset():
    with tempfile.TemporaryDirectory(prefix="cmsis-shared-") as temp:
        root = _copy_fixture(temp, "shared")
        solution = root / "solution.csolution.yml"
        text = solution.read_text(encoding="utf-8")
        solution.write_text(
            text.replace("  projects:", "  build-types:\n    - type: One\n    - type: Two\n\n  projects:"),
            encoding="utf-8",
        )
        output = _run(root, "cbuild", solution.name)
        assert "2 succeeded, 0 failed" in output
        assert (root / "native" / BINARY / IMAGE).is_file()
