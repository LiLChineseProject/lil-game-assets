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

主站使用 `https://lilchineseproject.github.io/lil-game-assets/` 作为素材基址。更新素材时，先更新并验证本仓库的 Pages 发布，再更新主站页面。`update_manifest.py` 用于重新生成校验清单。

主站的 `build_game_profiles.py` 与 `build_game_phone.py` 可把 `--asset-output` 指向本仓库相应目录，并通过 `--asset-base-url https://lilchineseproject.github.io/lil-game-assets/` 在生成的数据里写入公开素材地址。
