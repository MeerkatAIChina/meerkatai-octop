# Desktop 本地构建指南

## Windows 安装包本地构建（x64，从源码到 .exe）

在 Windows 上把 `desktop/` 打成 NSIS 安装包 `Mapid-desktop-win-x64-<版本>.exe`。macOS 的 DMG 需要 `hdiutil`，Windows 上做不了，交给 CI（`.github/workflows/octop-desktop.yml`）。

### 前置条件

| 项 | 说明 |
| ---- | ---- |
| Node 24 | `desktop/src` 的 Electron 工具链要求 |
| pnpm 12.15.0 | 版本在 `desktop/src/package.json` → `packageManager`。`corepack use pnpm@12.15.0` 会往该字段追加 sha512 哈希，用完 `git checkout -- desktop/src/package.json` 还原，不要提交。本机 corepack 生成的 `pnpm` 垫片可能损坏（报 "not recognized"），可直接调用 `C:\Users\<user>\AppData\Local\pnpm\.tools\pnpm\12.15.0\node_modules\@pnpm\exe.win32-x64\pnpm.exe` |
| Git Bash | `desktop/portable/*.sh` 是 bash 脚本 |
| Python ≥ 3.11（PATH 上的 `python`） | 只给工具脚本用；应用自身的 Python 运行时由 `bootstrap-runtime.sh` 下载 |
| uv | `package.sh` 用它按 `uv.lock` 安装依赖 |
| 依赖装一次 | `cd desktop/src && pnpm install`；前端 `dashboard/node_modules` 已存在时跳过 `npm ci`（否则可能撞上 esbuild.exe 被占用） |

### 流程与产物

| # | 步骤 | 命令 | 产物 | 首次 | 再次 |
| --- | --- | --- | --- | --- | --- |
| 1 | 前端 | `cd dashboard && npm run build` | `src/octop/dashboard/` | ~10 min | ~5 min |
| 2 | Python 运行时 | `bash desktop/portable/bootstrap-runtime.sh windows-amd64` | `desktop/portable/runtimes/windows-amd64/` | ~1 min | 秒级（已缓存） |
| 3 | green zip | `bash desktop/portable/package.sh windows-amd64` | `desktop/portable/release/Octop-portable-windows-amd64-<ver>.zip` | ~15 min | ~8 min |
| 4 | 暂存资源 | 见下文 | `desktop/src/resources/portable/` 仅 2 个文件 | 秒级 | 秒级 |
| 5 | Electron 壳 | `cd desktop/src && pnpm run build` | `desktop/src/out/` | ~30 s | ~20 s |
| 6 | 安装包 | `cd desktop/src && pnpm exec electron-builder --config electron-builder.config.ts --win nsis --x64` | `desktop/src/release/Mapid-desktop-win-x64-<ver>.exe` | ~25 min（含下载） | ~4 min |

版本号真源是 `pyproject.toml` 的 `version`。步骤 6 之前必须设置 `$env:OCTOP_VERSION = "<pyproject 版本>"`，否则安装包会带上 `desktop/src/package.json` 的占位版本 `0.1.0`。

国内网络在步骤 6 之前把 Electron 二进制切到镜像：

```powershell
$env:ELECTRON_MIRROR = "https://npmmirror.com/mirrors/electron/"
$env:ELECTRON_BUILDER_BINARIES_MIRROR = "https://npmmirror.com/mirrors/electron-builder-binaries/"
```

Open Computer Use 运行时（步骤 3 内部从 GitHub 下载）可用 `OCU_BASE_URL` 换镜像。

### 暂存资源（步骤 4）

`resources/portable/` 下**只能放两个文件**：green zip 和 `portable-version.json`。解压后的目录树不要放进去——Windows 安装器靠 NSIS `tar.exe` 在安装时把 zip 展开到 `resources/sidecar`，放目录树会让安装多写一遍 3.8 万个文件。

`portable-version.json` 的 `version` 用 pyproject 版本，`sha256` 是 zip 的哈希（Electron 壳启动时校验）。在仓库根目录执行：

```python
import hashlib, json, pathlib, shutil, zipfile

ver = "1.0.3b13"  # pyproject.toml
base = pathlib.Path("desktop/src/resources/portable")
for p in base.iterdir():
    p.unlink() if p.is_file() else shutil.rmtree(p)
shutil.copyfile(f"desktop/portable/release/Octop-portable-windows-amd64-{ver}.zip", base)
z = next(base.glob("*.zip"))
assert zipfile.is_zipfile(z)
manifest = {"version": ver, "sha256": hashlib.sha256(z.read_bytes()).hexdigest()}
(base / "portable-version.json").write_text(json.dumps(manifest) + "\n", encoding="utf-8")
```

### 产物命名

`electron-builder.config.ts` 里 `productName = "Mapid"` 决定安装向导文案、默认安装目录 `C:\Program Files\Mapid`、快捷方式和主程序 `Mapid.exe`；`artifactName` 为 `Mapid-desktop-${os}-${arch}-${version}.${ext}`。`${version}` 是 Electron 元数据版本，Electron 只认 SemVer，所以 PEP 440 的 `1.0.3b13` 在文件名和向导里显示为 `1.0.3-beta.13`——同一个版本的两种写法。

### 安装耗时（为什么不是 20 秒）

安装时要落盘约 6.6 万个文件：tar 解压 green zip 3.8 万个 + `compileall` 预编译字节码 2.8 万个。Windows 对每个新文件有 3–5 ms 固定开销（Defender 实时扫描），所以安装约 5 分钟；进度条会走，详情框有日志。上游官方包行为相同。

### 踩过的坑

| 现象 | 原因 | 处理 |
| ---- | ---- | ---- |
| 安装停在 40%，详情框空白，`resources\sidecar` 不存在 | `resources/portable` 里多放了解压目录，7z 阶段在写 3.8 万文件 | 只保留 zip + json |
| 安装报「portable-version.json missing」 | 漏了步骤 4 的 manifest | 生成它 |
| 产物叫 `…-0.1.0.exe`，壳内显示另一个版本 | 没传 `OCTOP_VERSION` | 步骤 6 前设置 |
| electron-builder `ECONNRESET` / `ETIMEDOUT` | GitHub 直连拉 Electron / NSIS 超时 | 镜像环境变量 |
| `package.sh` 打印 "zipping →" 后退出码 1，没有 zip 产出 | PATH 上的 `python3` 是微软商店占位 stub，退出码 49 | 已修：回退分支改用便携解释器（`runtime_python`） |
| `npm ci` 报 `EPERM unlink esbuild.exe` | 上一个 esbuild 进程还活着 | 结束 `esbuild.exe`，或直接 `npm install` |
