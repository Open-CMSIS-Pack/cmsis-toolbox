# Build Tools

<!-- markdownlint-disable MD013 -->
<!-- markdownlint-disable MD036 -->
<!-- markdownlint-disable MD060 -->

This chapter describes the tools [`cbuild`](#cbuild-invocation) (build projects), [`csolution`](#csolution-invocation) (transform *csolution project files*), and [`cpackget`](#cpackget-invocation) (manage software packs). It includes details on command line syntax and examples.

## Requirements

Install the CMSIS-Toolbox as described in chapter [Installation](installation.md).

The CMSIS-Pack repository must be present in the host development environment.

There are several ways to configure the CMSIS-Pack repository:

- Use the **`cpackget` Package Installer** command `init` to [initialize the CMSIS-Pack root directory](#initialize-cmsis-pack-root-directory), [update the pack index file](#update-pack-index). Then [add software packs](build-tools.md#add-packs).

- Share an existing CMSIS-Pack repository (i.e. from an IDE) via the environment variable `CMSIS_PACK_ROOT`.

## `cbuild` Invocation

Orchestrate the overall build steps utilizing the various tools of the CMSIS-Toolbox and a CMake-based compilation process.

```txt

Usage:
  cbuild [command] <name>.csolution.yml [options]

Commands:
  help        Help about any command
  list        List information about contexts, environment, targets and toolchains
  setup       Generate project data for IDE environment
  zephyr      Generate Zephyr module files from clayer input

Options:
  -a, --active arg                     Select active target: <target-type>[@<target-set>]
      --build-commands[=true|false]    Show command invocations during build process
      --cbuildgen[=true|false]         Generate legacy *.cprj files and use cbuildgen backend
  -C, --clean[=true|false]             Remove intermediate and output directories
  -c, --context arg [...]              Input context names [<project-name>][.<build-type>][+<target-type>]
  -S, --context-set[=true|false]       Select the context names from cbuild-set.yml for generating the target application
  -d, --debug[=true|false]             Enable debug messages of the cmsis build tools
      --frozen-packs[=true|false]      Pack list and versions from cbuild-pack.yml are fixed and raises errors if it changes
  -g, --generator arg                  Select build system generator (default "Ninja")
  -h, --help[=true|false]              Print usage
  -j, --jobs int                       Number of job slots for parallel execution (default 8)
  -l, --load arg                       Set policy for packs loading [latest | all | required] (default "required")
      --log arg                        Save output messages in a log file
  -n, --no-schema-check[=true|false]   Skip schema check
  -O, --output arg                     Base folder for output files, 'outdir' and 'tmpdir' (default "Same as '*.csolution.yml'")
  -p, --packs[=true|false]             Download missing software packs with cpackget
  -q, --quiet[=true|false]             Suppress output messages except build invocations
  -r, --rebuild[=true|false]           Remove intermediate and output directories and rebuild
  -s, --schema[=true|false]            Validate project input file(s) against schema [deprecated]
      --skip-convert[=true|false]      Skip csolution convert step
  -t, --target arg                     Optional CMake target name
      --toolchain arg                  Input toolchain to be used
      --update-rte[=true|false]        Update the RTE directory and files
  -v, --verbose[=true|false]           Enable verbose messages from toolchain builds
  -V, --version[=true|false]           Print version

Use "cbuild [command] --help" for more information about a command.
```

!!! Note
    By default, the `cbuild` invocation does not update the [**RTE Directory**](build-overview.md#rte-directory-structure). If required, use the option `--update-rte`.

**Verbosity Levels**
| Mode | Description |
|------|-------------|
| quiet | Show only errors or fatal conditions |
| normal | Include build steps and warnings |
| verbose | Include command-line invocation and info messages |
| debug | Include internal process steps and debug messages |

## `csolution` Invocation

Create build information for embedded applications that consist of one or more related projects.

```text
csolution: Project Manager 2.16.0 (C) 2022-2026 Arm Ltd. and Contributors

Usage:
  csolution <command> [<name>.csolution.yml] [options]

Commands:
  check pack-updates            Check existing project for potential pack updates
  convert                       Convert user input *.yml files to *.cbuild.yml files
  list boards                   Print list of available board names
  list configs                  Print list of configuration files
  list contexts                 Print list of contexts in a <name>.csolution.yml
  list components               Print list of available components
  list debuggers                Print list of debuggers from debug-adapters.yml
  list dependencies             Print list of unresolved project dependencies
  list devices                  Print list of available device names
  list environment              Print list of environment configurations
  list examples                 Print list of examples
  list templates                Print list of csolution project templates
  list generators               Print list of code generators of a given context
  list layers                   Print list of available, referenced and compatible layers
  list npus                     Print list of available NPUs
  list packs                    Print list of used packs from the pack repository
  list targets                  Print list of targets (<target-type>[@<target-set>]) in a <name>.csolution.yml
  list toolchains               Print list of supported toolchains
  run                           Run code generator
  rpc                           Run remote procedure call server
  update-rte                    Create/update configuration files and validate solution

Options:
  -a, --active arg              Select active target: <target-type>[@<target-set>]
  -c, --context arg [...]       Input context names [<project-name>][.<build-type>][+<target-type>]
  -d, --debug                   Enable debug messages
  -D, --dry-run                 Enable dry-run
  -e, --export arg              Set suffix for exporting <context><suffix>.cprj retaining only specified versions
  -f, --filter arg [...]        Filter output by word or string; repeat the option for multiple filters
  -g, --generator arg           Code generator identifier
  -l, --load arg                Set policy for packs loading [latest | all | required]
  -L, --clayer-path arg         Set search path for external clayers
  -m, --missing                 List only required packs that are missing in the pack repository
  -n, --no-check-schema         Skip schema check
  -N, --no-update-rte           Skip creation of RTE directory and files
  -o,-O --output arg            Base folder for output files, 'outdir' and 'tmpdir' (default "Same as '*.csolution.yml'")
  -q, --quiet                   Run silently, printing only error messages
  -S, --context-set             Select the context names from cbuild-set.yml for generating the target application
  -t, --toolchain arg           Selection of the toolchain used in the project optionally with version
  -v, --verbose                 Enable verbose messages
  -V, --version                 Print version

Use 'csolution <command> -h' for more information about a command.
```

## `cpackget` Invocation

Manage the installation of *software packs* on the host computer.

``` txt
cpackget version 2.3.0 (C) 2021-2023 Linaro, 2024-2026 Arm Ltd.

Usage:
  cpackget [command] [flags]

Available Commands:
  add                 Add Open-CMSIS-Pack packages
  checksum-create     Generates a .checksum file containing the digests of a pack
  checksum-verify     Verifies the integrity of a pack using its .checksum file
  completion          Generate the autocompletion script for the specified shell
  connection          Check online connection to default or given URL
  find                Find devices and boards online
  help                Help about any command
  init                Initializes a pack root folder
  list                List installed packs
  rm                  Remove Open-CMSIS-Pack packages
  signature-create    Digitally signs a pack with a X.509 certificate or PGP key
  signature-verify    Verifies a signed pack
  update              Update Open-CMSIS-Pack packages to latest
  update-index        Update the public index
  update-target-index Rebuild the installed target index offline

Flags:
  -C, --concurrent-downloads uint   Number of concurrent batch downloads. Set to 0 to disable concurrency (default 20)
  -h, --help[=true|false]           help for cpackget
  -R, --pack-root string            Specifies pack root folder. Defaults to CMSIS_PACK_ROOT environment variable (default "C:\\Users\\reikei01\\AppData\\Local\\Arm\\Packs")
  -q, --quiet[=true|false]          Run cpackget silently, printing only error messages
  -T, --timeout uint                Set maximum duration (in seconds) of a download. Disabled by default
  -v, --verbose[=true|false]        Sets verboseness level: None (Errors + Info + Warnings), -v (all + Debugging). Specify "-q" for no messages
  -V, --version[=true|false]        Prints the version number of cpackget and exit

Use "cpackget [command] --help" for more information about a command and command-specific flags.
```

By default, `cpackget` reports warnings, errors, and a concise summary of operations and progress. Use `--verbose` to include debugging details or `--quiet` to print only error messages.

## Command Examples

### List Environment

Print the settings of the host development environment to verify the correctness of the tool installation.

```shell
cbuild list environment
```

### List Available Toolchains

Print the installed toolchains in the  host development environment to identify the available compilers. The option `--verbose` provides additional path information.

```shell
cbuild list toolchains -v
```

### Build a Project

This command builds a project that is defined in the file `example.csolution.yml`:

```shell
cbuild example.csolution.yml
```

A *csolution project* that defines a [debugger](build-overview.md#run-and-debug-configuration) using `target-set:` should be build using the option `--active` that selects the target in the format `<target-type>[@<target-set>]`.

```shell
cbuild example.csolution.yml --active MyBoard
```

Options allow to rebuild and download missing software packs or to select specific context settings:

```shell
cbuild example.csolution.yml --rebuild --packs --context .Release
```

For reproducible builds in CI environments, fixed software pack versions are provided by the file `*.cbuild-pack.yml`. An error is reported if the file `*.cbuild-pack.yml` does not exist or packs are added/removed. Refer to [reproducible builds](build-overview.md#reproducible-builds) for more information.

```shell
cbuild example.csolution.yml --frozen-packs --packs --rebuild
```

It is also possible to overwrite the toolchain selection and use a different toolchain for translation:

```shell
cbuild example.csolution.yml --toolchain GCC
```

The `--toolchain` option is useful for:

- Test a new compiler or a different compiler version for the overall project.
- For unit test applications to allow the usage of different compilers.

In [DevOps systems](#devops-usage) that run CI test with a matrix build, it is sometimes required to separate the output of various builds. The option `--output` adds a prefix to the [output directory](YML-Input-Format.md#output-dirs) for `outdir:`, `tmpdir:` and build information files. The following commands build the project with the AC6 and GCC compiler and separate the directories for output and temporary files.

```shell
cbuild example.csolution.yml --toolchain AC6 --output outAC6
cbuild example.csolution.yml --toolchain GCC --output outGCC
```

!!! Note
    The `--output` option may be used by an IDE environment to location build information files outside of the user space.

### Update RTE Configuration Files

The [Component Configuration​](build-overview.md#directory-structure) is stored in the [RTE directory](build-overview.md#rte-directory-structure). When files are missing or new software pack versions are installed, it might be required to update the RTE configuration files:

```shell
csolution update-rte example.csolution.yml
```

### Add Software Packs

To install software packs from a public web service, run:

```shell
cpackget add Arm::CMSIS
cpackget add Arm::CMSIS@6.1.0     # optional with version specification
```

### Check for Pack Updates

Print the available updates for packs used by an existing project. With the option `--verbose`, the output includes release notes for newer versions and the local path of project-specified packs, when available. The list can be filtered by words provided with the option `--filter`:

```shell
csolution check pack-updates mysolution.csolution.yml --verbose --filter "USB"
```

### List Installed Packs

Print a list of installed packs. The list can be filtered by words provided with the option `--filter`:

```shell
csolution list packs [--filter "string" ]
```

Print a list of packs that are required by the `example.csolution.yml`.

```shell
csolution list packs example.csolution.yml
```

### Install Missing Packs

Print a list of missing packs required by the `example.csolution.yml` but not available
in the pack repository to the file `packs.txt`. These missing packs can then be installed using the [`cpackget`](#cpackget-invocation) tool.

```shell
csolution list packs example.csolution.yml -m >packs.txt
cpackget update-index               # optional to ensure that pack index is up-to-date
cpackget add -f packs.txt
```

### List Devices, Boards or NPUs

Print a list of available device, board or NPU names. The list can be filtered by words provided with the option `--filter`:

```shell
csolution list devices
csolution list boards --filter NXP
csolution list npus --filter Ethos-U55 --filter 128MACs
```

### List Debug Adapters

List the debug adapters registered with the CMSIS-Toolbox. The names in the default output are the values accepted by [`debugger: name:`](YML-Input-Format.md#debugger). Use `--verbose` to show aliases that are also accepted, and `--filter` to restrict the list.

```shell
csolution list debuggers
csolution list debuggers --filter pyOCD --verbose
```

Example output:

```text
CMSIS-DAP@pyOCD
  CMSIS-DAP
  DAP-Link
ST-Link@pyOCD
  ST-LINK
```

### List Examples

List examples provided by the installed software packs. Each entry identifies the example and its originating pack. Use one or more `--filter` options to find matching examples. The `--verbose` option adds the description, documentation, supported development environments, source folder, load file, and supported boards when that information is provided by the pack.

```shell
csolution list examples
csolution list examples --filter Blinky
csolution list examples --filter Blinky --filter STM32 --verbose
```

Example output:

```text
Blinky (Keil::B-U585I-IOT02A_BSP@3.0.0)
  description: CMSIS-RTOS2 Blinky example with VIO
  environment: csolution
    load: <pack-root>/Keil/B-U585I-IOT02A_BSP/3.0.0/Examples/Blinky/Blinky.csolution.yml
```

### List Project Templates

List project templates provided by installed software packs. Each entry identifies the template and its originating pack. Use `--filter` to restrict the list. The `--verbose` option adds the template description, directory, and `*.csolution.yml` file.

```shell
csolution list templates
csolution list templates --filter CubeMX --verbose
```

Example output:

```text
CubeMX Basic solution (Keil::STM32U5xx_DFP@3.2.0)
  description: Create a CubeMX basic solution with project
  path: <pack-root>/Keil/STM32U5xx_DFP/3.2.0/Templates/CubeMX
  file: <pack-root>/Keil/STM32U5xx_DFP/3.2.0/Templates/CubeMX/CubeMX.csolution.yml
```

### List Unresolved Dependencies

Device, board, and software components are specified as part of the `*.csolution.yml` and `*.cproject.yml` files. Print a list of unresolved project dependencies. The list can be filtered by words provided with the option `--filter`:

```shell
csolution list dependencies mysolution.csolution.yml [-f "WORDS" | -f WORD [-f WORD]...]
```

### Create Build Information

Convert `example.csolution.yml` into build information files.

```shell
csolution convert example.csolution.yml
```

Convert specific contexts of a `*.csolution.yml` file into build information files.

```shell
csolution convert SimpleTZ.csolution.yml -c CM33_s.Debug -c CM33_ns.Release+FVP
```

### List Compatible Layers

List compatible layers for `./fxls8962_normal_spi.csolution.yml` and the context `*+frdmk22f_agmp03`. This contains also setup information.

```shell
csolution list layers ./fxls8962_normal_spi.csolution.yml -c *+frdmk22f_agmp03
```

Refer to [Software Layers](build-overview.md#software-layers) for more information.

### Use Generators

List external code generators that are used to create software components. It outputs the generator ID that is required for the `run` command. When using the option `--verbose`, the generator out directory is listed.

```shell
csolution list generators mysolution.csolution.yml -v
```

Run a generator (in this case, STM32CubeMX) for a specific project context.  Note that the context can be omitted when the same generator output directory is used.

```shell
csolution run -g CubeMX mysolution.csolution.yml -c Blinky.Debug+STM32L4
```

### Legacy Context Set

!!! Note
    Use a [`target-set:`](build-overview.md#working-with-target-set) and `--active` for new projects. Context sets are retained for legacy projects.

The option `--context-set` saves selected `--context` options in `SimpleTZ.cbuild-set.yml` or reuses that selection. Refer to [file structure of `*.cbuild-set.yml`](YML-CBuild-Format.md#cbuild-setyml) for details.

```shell
cbuild SimpleTZ.csolution.yml -S -c CM33_s.Release -c CM33_ns.Debug
```

Read the previously stored `--context` setup from the file `SimpleTZ.cbuild-set.yml`.

```shell
cbuild SimpleTZ.csolution.yml -S
```

### List configuration files

List all configuration files that belong to software components and are stored in the [RTE directory](build-overview.md#rte-directory-structure). When [updating software packs](CreateApplications.md#update-software-packs), it also shows the update status of each file.

```shell
csolution list configs SimpleTZ.csolution.yml -S
```

### Setup Project (for IDE)

In an IDE environment, this command downloads missing packs creates [build information files](YML-CBuild-Format.md), and generates the file `compile_commands.json` for IntelliSense. Refer to [cbuild setup command](build-operation.md#details-of-the-setup-mode) for more information.

```shell
cbuild setup example.csolution.yml --active <target-type>[@<target-set>] --packs [--build-commands]
```

Add `--build-commands` to display the commands executed while generating the compilation database. This is useful when diagnosing toolchain or `compile_commands.json` generation problems.

### Specify CMSIS-Pack root directory

`cpackget` is compatible with other CMSIS-Pack management tools, such as the Pack Installer, available in MDK or Eclipse
variants. There are two ways to specify the CMSIS-PACK root directory:

1. With the `CMSIS_PACK_ROOT` environment variable.
   Refer to [Installation: Environment Variables](installation.md#environment-variables).

2. With the option `--pack-root <path>`, for example:

```shell
cpackget add Vendor.PackName --pack-root ./MyLocal/Packs
```

!!! Note
    As the various tools of the CMSIS-Toolbox all rely on the CMSIS-Pack root directory, it is recommended to use the `CMSIS_PACK_ROOT` environment variable.

### Initialize CMSIS-Pack root directory

CMSIS-Packs are typically distributed via a public web service that offers a
[**Pack Index File**](https://open-cmsis-pack.github.io/Open-CMSIS-Pack-Spec/main/html/createPackPublish.html#packIndexFile)
of available software packs. To initialize the CMSIS-Pack root directory, run the command:

```shell
cpackget init https://www.keil.com/pack/index.pidx
```

This command creates in the CMSIS-PACK root directory the following sub-directories.

Sub-Directory   | Content
:---------------|:------------------------
`.Web`          | [**Pack Index File**](https://open-cmsis-pack.github.io/Open-CMSIS-Pack-Spec/main/html/createPackPublish.html#packIndexFile) of a public web service and cached `*.PDSC` files for packs that have been requested.
`.Download`     | Packs that are installed from a web service. Stores `*.PDSC` pack description file, `*.pack` content file, and related license information.
`.Local`        | Index file `local_repository.pidx` that points to local installations for the development of a software pack. Contains also the `*.PDSC` files from private software packs.

The `cpackget init` command [initializes the CMSIS-Pack root directory](#initialize-cmsis-pack-root-directory) but does not download PDSC files. Combined with the option `--all-pdsc-files` it also downloads the PDSC files available in the public index, except those of deprecated packs. Add `--deprecated` to include deprecated PDSC files.

```shell
cpackget init https://www.keil.com/pack/index.pidx --all-pdsc-files
cpackget init https://www.keil.com/pack/index.pidx --all-pdsc-files --deprecated
```

### Update Pack Index

When new software packs are available on a public web service, the local copy of the **Pack Index File** requires an update. To update the **Pack Index File**, run:

```shell
cpackget update-index
```

The option `--sparse` avoids updating the PDSC files and improves, therefore, the speed.

```shell
cpackget update-index --sparse
```

Use the option `--all-pdsc-files` to download all current PDSC files available in the public index. PDSC files of deprecated packs are excluded by default; add `--deprecated` to include them.

```shell
cpackget update-index --all-pdsc-files
cpackget update-index --all-pdsc-files --deprecated
```

### Find Devices and Boards

The `cpackget find` command uses a web service to identify packs that provide a device or board.

```shell
cpackget find device stm32h757
cpackget find device NXP::LPC55
cpackget find board nucleo-h743zi
cpackget find board STMicroelectronics::STM32N6570-DK:Rev.C
```

A  `Vendor::` prefix and `:Revision` may be applied.

Add `--mounted-devices` to display the devices mounted on a board and the packs that provide them.

```shell
cpackget find board NXP::LPCXpresso812MAX --mounted-devices
```

Search results use the latest available packs. Installed pack versions and registered local packs are shown with their locations, but installed packs are not used as an offline fallback for the online search.

### Installed Target Index

`cpackget` maintains the file `.Targets/index.tidx` in the [`CMSIS_PACK_ROOT` directory](installation.md#cmsis_pack_root) which lists devices and boards from the installed version of each public pack and from registered local PDSC files. Mounted-device entries contain target identities; their providers are resolved through the device entries in the same index.

The index is updated automatically when `cpackget` installs, updates, removes, or registers packs. After packs are copied manually, or to recover from an index update error, rebuild the index without network access:

```shell
cpackget update-target-index
cpackget update-target-index --pack-root <path/to/pack-root>
```

A malformed source PDSC causes the rebuild to fail without replacing the previous index. Consumers should identify entries by their target and provider identities and must not rely on the XML element order.

### Add packs

There are different ways to install software packs.

#### Install public packs

The commands below install software packs from a public web service. The available packs along with download URL and version information are listed in the **Pack Index File**.

When adding a public pack, `cpackget` updates the public index when its daily update is due. It downloads or refreshes only the PDSC files required for the requested pack and its dependencies; a local copy of every PDSC file listed in the public index is not required. Other PDSC files already cached in `.Web` are not refreshed by this operation. The default output summarizes the index operation and reports progress for PDSC files that were actually updated. It does not check local pack repositories during this automatic update. If downloading a valid new `index.pidx` fails, `cpackget` issues a warning and uses the existing index, when available.

Check if a pack is installed. If not, install the latest version of a public software pack:

```shell
cpackget add Vendor.PackName                   # or
cpackget add Vendor::PackName
```

Update an installed pack to the latest version of a public software pack:

```shell
cpackget add Vendor.PackName@latest           # or
cpackget add Vendor::PackName@latest
```

Install a specific version of a public software pack:

```shell
cpackget add Vendor.PackName.x.y.z            # or
cpackget add Vendor::PackName@x.y.z
cpackget add Vendor::PackName@>=x.y.z         # check if there is any version greater  or equal to x.y.z, install latest
```

Install latest version of a public software pack with the same major version or same major/minor version. Within the rules of semantic versioning only compatible packs are used.

```shell
cpackget add Vendor::PackName@^x.y.z         # check if there is any version greater or equal to x.y.z, but with same major version x
cpackget add Vendor::PackName@~x.y.z         # check if there is any version greater or equal to x.y.z, but with same major/minor version x.y
```

#### Install packs for a device or board

When the required pack name is not known, `cpackget add device` and `cpackget add board` search by target and install the matching pack set:

```shell
cpackget add device stm32h757
cpackget add board nucleo-h743zi
```

These commands accept the same case-insensitive target patterns, optional `Vendor::` prefix, and optional board `:Revision` suffix as [`cpackget find`](#find-devices-and-boards). Installing for a board resolves both the board pack and the packs that provide its mounted devices.

Installation proceeds only when all matches resolve to one complete pack set. Ambiguous or unresolved results stop before installation and list candidate packs for explicit selection. The normal dependency and license options of `cpackget add` also apply to target-based installation. Target subcommands cannot be combined with positional pack identifiers, pack-list files, or license extraction.

#### Install a list of software packs

Frequently, a list of software packs should be installed that are used by a project. A text file can specify a list of packs, whereby each line specifies a single pack, optionally with version information as shown above:

```shell
cpackget add -f list-of-packs.txt
```

Content of `list-of-packs.txt`:

```txt
ARM::CMSIS
ARM::CMSIS-Driver
ARM::CMSIS-FreeRTOS@10.4.6
ARM::mbedTLS@1.7.0
AWS::backoffAlgorithm@1.0.0-Beta
  :
```

#### Accept End User License Agreement (EULA) from the command line

Some packs come with licenses. By default, `cpackget` will prompt the user's acceptance of this license agreement. For
automated installation of software packs, this user prompting can be suppressed with the command line flag `--agree-embedded-license`:

```shell
cpackget add -f list-of-packs.txt --agree-embedded-license
```

In some cases, the user might want to only extract the license agreement of the software pack. This is supported by the
command line flag `--extract-embedded-license`:

```shell
cpackget add --extract-embedded-license Vendor.PackName
```

The extracted license file will be placed next to the pack. For example, if Vendor.PackName.x.y.z had a license file named `LICENSE.txt`, cpackget would extract it to `.Download/Vendor.PackName.x.y.z.LICENSE.txt`.

#### Work behind a proxy

Sometimes, `cpackget` seems to be unable to download software packs, for example, when used behind a corporate firewall. Typically this is indicated by error messages such as:

<!-- markdownlint-capture -->
<!-- markdownlint-disable MD013 -->

```txt
E: Get "<url>/<pack-name>.pack": dial tcp <ip-address>: connectex: No connection could be made because the target machine actively refused it.
E: failed to download the file
```

<!-- markdownlint-restore -->

In such cases, accessing the Internet via a proxy might be required. This can be done via environment variables that are used by `cpackget`:

```shell
# Windows
set HTTP_PROXY=http://my-proxy         # proxy used for HTTP requests
set HTTPS_PROXY=https://my-https-proxy # proxy used for HTTPS requests

# Unix
export HTTP_PROXY=http://my-proxy         # proxy used for HTTP requests
export HTTPS_PROXY=https://my-https-proxy # proxy used for HTTPS requests
```

Then **all** HTTP/HTTPS requests will be going through the specified proxy.

#### Install a private software pack

A software pack can be distributed via different methods, such as file exchange systems.

Once the software pack is available on the local computer, it can be installed by referring to the `*.pack` file
itself:

```shell
cpackget add <path>/Vendor.PackName.x.y.z.pack
```

For a local `*.pack` file, `cpackget` automatically skips the public-index update. The installation therefore works without a network connection; no offline option is required. Pack dependencies must already be locally available, or the pack can be installed with `--no-dependencies` when resolving them is not required.

A software pack that is available for download via a URL can be downloaded and installed with:

```shell
cpackget add https://vendor.com/example/Vendor.PackName.x.y.z.pack
```

#### Install a repository

During the development of a software pack, it is possible to mark the content of a local directory (that typically reflects the repository of the software pack) as a software pack.  In this case, the `*.pdsc` file is specified as shown below:

```shell
cpackget add <local_path>/Vendor.PackName.pdsc
```

Example:

```shell
cpackget add /work/IoT_Socket/MDK-Packs.IoT_Socket.pdsc
```

### List all software packs

List of all installed packs that are available in the CMSIS-Pack root directory.

```shell
cpackget list
```

This will include all packs that are installed via `cpackget add` command, regardless of the source of the software
pack. There are also a couple of flags that allow listing extra information.

List all cached packs that are present in the `.Download/` folder:

```shell
cpackget list --cached
```

List all non-deprecated packs present in the local copy of the **Pack Index File** (`index.pidx`):

```shell
cpackget list --public
```

List only deprecated packs in the public index:

```shell
cpackget list --deprecated
```

Deprecated packs and their PDSC files are excluded from normal public listings and bulk PDSC downloads, but a deprecated pack can still be installed by specifying its pack ID explicitly.

!!! Note
    [Update Pack Index File](#update-pack-index) before using the `list` command to list all public software packs.

### Remove packs

The commands below demonstrate how to remove packs. This is independent of how the software pack was added.

Remove a software pack with a specific version:

```shell
cpackget rm Vendor.PackName.x.y.z      # or
cpackget rm Vendor::PackName@x.y.z
```

Remove all versions of a software pack:

```shell
cpackget rm Vendor.PackName            # or
cpackget rm Vendor::PackName
```

The procedure is the same as above, but you should also remove the cached files related to this pack from the `.Download/` directory.

```shell
cpackget rm --purge Vendor.PackName`
```

Remove a pack that was [installed via a repository](#install-a-repository).

```shell
cpackget rm Vendor.PackName.pdsc
```

!!! Note
    Remove a local pack with `cpackget rm` before deleting or moving its PDSC file.

## DevOps Usage

The CMSIS-Toolbox supports Continuous Integration (CI) tests in DevOps systems. The `./out` directory contains all build artifacts of an application for execution on physical hardware or simulation models. [Arm Fixed Virtual Platforms (FVPs)](YML-Input-Format.md#arm-fvp) enable unit and integration testing with simulation models and virtual interfaces. Using [software layers](build-overview.md#software-layers) allows the same application to be tested on physical hardware or an FVP simulation model. The following commands show typical usage of the CMSIS-Toolbox build system in CI environments.

The commands below show typical builds in a CI system. Using `--packs` installs all public packs with implicit acceptance of licenses. This command builds all projects, target-types, and build-types. Using [`--context`](build-overview.md#context) reduces the scope of the build. Using [`--frozen-packs`](build-overview.md#reproducible-builds) uses exactly the packs that are specified in the file `*.cbuild-pack.yml`.

```shell
cbuild Hello.csolution.yml --packs                          # install packs and build all targets
cbuild Hello.csolution.yml --packs --active FVP-SSE-300     # build FVP target
cbuild Hello.csolution.yml --packs --frozen-packs           # use exact pack versions of *.cbuild-pack.yml
```

Packs that are not public are installed using `cpackget`.  The following commands use the MDK-Middleware development repository to install a pre-release pack in a GitHub Actions CI workflow.

```yml
    - name: Checkout MDK-Middleware
      uses: actions/checkout@v4
      with:
        repository: ARM-software/MDK-Middleware
        path: ./MDK-Middleware

    - name: Initialize CMSIS pack system and use MDK-Middleware pack from development repo
      run: |
        cpackget init https://www.keil.com/pack/index.pidx
        cpackget update-index
        cpackget add ./MDK-Middleware/Keil.MDK-Middleware.pdsc
```

### Examples

Several [Arm examples](https://github.com/Arm-Examples) show CI workflows using the CMSIS-Toolbox.

Example            | Description
:------------------|:------------------
[AVH-Hello](https://github.com/Arm-Examples/AVH-Hello) | Build and execution test for a "Hello World" example using a GitHub Actions matrix with Cortex-M FVP simulation models and Arm Compiler or GCC.
[AVH_CI_Template](https://github.com/Arm-Examples/AVH_CI_Template)     | CI Template for unit test automation that uses GitHub Actions.
[CMSIS Version 6](https://github.com/ARM-software/CMSIS_6/actions) | Runs a CMSIS-Core validation test across the supported processors using multiple compilers.
[RTOS2 Validation](https://github.com/ARM-software/CMSIS-RTX/actions) | Runs the CMSIS-RTOS2 validation across Keil RTX using source and library variants.
[STM32H743I-EVAL_BSP](https://github.com/Open-CMSIS-Pack/STM32H743I-EVAL_BSP) | Build test of a Board Support Pack (BSP) with MDK-Middleware [Reference Applications](ReferenceApplications.md) using Arm Compiler or GCC. The artifacts store the various example projects for testing on the hardware board.

## Static Code Analysis

For a standard *csolution project*, `cbuild setup` generates the compiler input required by static code analysis tools for every context that belongs to the active target-set:

```shell
cbuild setup MyApp.csolution.yml --active MyTarget --packs --frozen-packs
```

By default, the files are generated in `out/<project>/<target>/<build>`:

- `compile_commands.json` lists each source file with its working directory, compiler, and command-line options.
- `compile_macros.h` contains the compiler's built-in macros. It is already included by the commands in `compile_commands.json` and normally does not need to be configured separately in the analyzer.

The actual location is controlled by [`output-dirs:`](YML-Input-Format.md#output-dirs). Use the generated context information referenced by `<solution>.cbuild-idx.yml` to locate the output directory instead of assuming the default path.

For desktop use, select `compile_commands.json` as the compilation database in the analyzer. In CI, install the required packs, run `cbuild setup` in a clean workspace, and pass the generated database to the analysis step. The option `--frozen-packs` ensures that the pack versions recorded in `*.cbuild-pack.yml` are used, which makes the analysis configuration reproducible. For example, an analyzer that accepts a compilation database may be invoked as follows (replace the option with that tool's syntax):

```shell
cbuild setup MyApp.csolution.yml --active MyTarget --packs --frozen-packs
analyzer --compilation-database out/MyApp/MyTarget/Debug/compile_commands.json
```

Some analyzers capture compiler invocations instead of importing a compilation database. For example, configure [CodeSonar C/C++ build analysis](https://support-resources.codesecure.com/integrations/gitlab/documentation) to observe a clean build after project setup:

```shell
cbuild setup MyApp.csolution.yml --active MyTarget --packs --frozen-packs
cbuild MyApp.csolution.yml --active MyTarget --rebuild --frozen-packs
```

Run the second command under the CodeSonar build-capture command for the installed CodeSonar version, then perform the CodeSonar analysis and upload. The generated `compile_commands.json` and `compile_macros.h` remain useful for checking the resolved compiler configuration and for integrations that accept a compilation database directly.

For other project types, the analysis input differs:

- For a native CMake project, use `compile_commands.json` from the native build directory when CMake exports it. In preset mode, IDEs and analyzers can locate that directory through `cmake.preset.binary-dir` in `*.cbuild.yml`. [Native CMake Project Integration](build-operation.md#native-cmake-project-integration)
- A [West project](build-operation.md#west-integration) uses the compilation database generated by West; CMSIS-Toolbox does not add `compile_macros.h` to it.

## IDE Usage

An IDE may use the following `cbuild setup` command to set up the project outline view and get information about components and software layers.

```shell
cbuild setup example.csolution.yml --active <target-type>[@<target-set>] [--packs] [--update-rte] [--build-commands]
```

The command above is used when the IDE starts:

- The option `--active` uses one `target` in the format `<target-type>[@<target-set>]` that may specify multiple related projects.
- The option `--packs` can enable the download of missing software packs that are public.
- The option `--update-rte` is used when the IDE changes `device:`, `board:` or `component:` settings.
- The option `--build-commands` displays command invocations during compilation-database generation and is intended for diagnostics.

The `cbuild setup` command creates [build information files](YML-CBuild-Format.md), `compile_commands.json`, and `compile_macros.h` for IDE language services and [Static Code Analysis](#static-code-analysis). Refer to [cbuild setup command](build-operation.md#details-of-the-setup-mode) for more information.

### Project Outline View

The project outline view in an IDE may utilize the project files as described below:

- The file `*.csolution.yml` contains the overall structure of projects, `build-types`, and `target-types`.
- The file `*.cproject.yml` provides the source groups, source files, and the list of components (but without source files).
- The files `*.clayer.yml` or `*.cgen.yml` contain software layers with additional source groups, source files, and components. The `*.cbuild.<context>.yml` files provide the exact location of these files, for example, when variables are used.

Using the above information, it is possible to create an outline view, but without the file list for components. For software layers, the content may require the `*.cbuild.<context>.yml` files that are generated with the `cbuild setup` command.

The `cbuild-idx.yml` file provides the exact location of all `*.cbuild.<context>.yml` files that are used for the selected target. The `*.cbuild.<context>.yml` files contain for the components source files, configuration file information, API header files, user code templates, generator information, and links to documentation. The project outline view may provide access to this information.

### Build Process

An IDE may use the following `cbuild` command to build the overall application.

```shell
cbuild example.csolution.yml --active <target-type>[@<target-set>] [--packs] [--quite] [--rebuild]
```

- The option `--active` selects a target along with projects and debugger configuration.
- The option `--packs` can be enable the download missing software packs that are public.
- The option `--quite` suppresses details about the build process.
- The option `--rebuild` may be used to force a complete rebuild of the output files.
