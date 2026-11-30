# Lessons in Love 攻略游戏模式素材

供 [攻略游戏模式](https://lilchineseproject.github.io/game-mode.html#home)读取的界面图片、角色资料图片、事件查询图片与字体。页面代码和事件数据保留在主站仓库。

- `assets/game-menu/`：主界面封面、边框与字体。
- `assets/game-profiles/`：角色资料背景、服装、头像版本与入口图。
- `assets/finder-modes/`、`assets/finder-full-menu/`、`assets/finder-tracker/`：事件查询入口与列表图片。
- `assets/game-phone/`：短信图标和已核对的卡片图片。
- `assets/guide-menu/`：攻略旧版页面的导航图片。
- `assets/fonts/`：攻略页面使用的游戏标题字体。
- `assets/legacy/`：原页面内嵌的头像、立绘及其他图片。
- `manifest.json`：每个素材的相对路径、字节数与 SHA-256，用于发布核验。
- `compression-map.json`：2026-11-30 压缩批次的原图片路径、原 SHA-256 与 AVIF 对应关系。

主站使用 `https://lilchineseproject.github.io/lil-game-assets/` 作为素材基址。更新素材时，先更新并验证本仓库的 Pages 发布，再更新主站页面。`update_manifest.py` 用于重新生成校验清单。

主站的 `build_game_profiles.py` 与 `build_game_phone.py` 可把 `--asset-output` 指向本仓库相应目录，并通过 `--asset-base-url https://lilchineseproject.github.io/lil-game-assets/` 在生成的数据里写入公开素材地址。

## AVIF 素材

2026-11-30 接入用户压缩的 815 张 AVIF 图片：图片总大小从 254,858,751 字节（243.05 MiB）降为 22,332,288 字节（21.30 MiB），减少 91.24%。图片路径保持目录和主文件名，仅扩展名改为 `.avif`；四份字体未改动。

主站用 `gameAssetUrl()` 将本仓库的 PNG、WebP、JPEG 图片地址转换为 AVIF 地址。封面、服装和头像的原逻辑 ID 不变，因此已有浏览器保存的选择可继续使用。数据文件中的原扩展名是逻辑输入，并非最终图片请求。

生成脚本仍读取游戏的原素材并生成原格式文件。以后新增或重新生成图片时，需要先转换出同目录、同主文件名的 AVIF，保留尺寸与透明通道，再运行 `python update_manifest.py` 并核对主站实际图片请求。不要在尚未生成对应 AVIF 时发布新的图片 ID。

首次切换格式须分阶段发布：先在素材站提供 AVIF 并暂留旧图片，确认 AVIF 可访问后发布主站引用，最后清除旧图片并重建清单。直接先发布删除旧图片的版本，会使尚未更新的主站页面找不到图片；已打开的旧页面需要刷新。历史原图仍可从此仓库的 Git 历史中恢复。
