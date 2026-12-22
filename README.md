# 买菜刚刚好（临时名）

把抖音、小红书上想吃的教程收成自己的菜单，再按 3 天一轮规划：做哪几道、买多少，让生鲜至少用掉 90%。

现在处于试市场阶段：只有预览和宣传页，还没有程序代码。

- 宣传页：`promo/index.html`，小红书图：`promo/cards/`，抖音视频：`promo/video.mp4`（在 `promo/` 里运行 `node render-video.mjs video.mp4` 重新生成，约 1 分半），发布文案：`promo/post-copy.md`

![新动线](design/preview/flow.png)

- 可点击的预览：<https://claude.ai/artifact/FaFkvsKoLxuoWbGMiVNouL>（默认只有所有者能打开）
- `docs/product.md`：已定的事、动线、导入实测和待定问题
- `design/build_flow.py`：生成全部界面到 `design/project/`；新动线的逻辑在 `flow_logic.js`，第一版在 `build.py`
- `design/render.mjs`：渲染预览图。`node render.mjs flow` 出新动线，`node render.mjs v1` 出第一版，再加屏名只出一屏
- `design/gen_images.py`：生成 `design/img/` 里的插图

以上命令都在 `design/` 里运行。除两道抖音菜的做法外，菜谱、规格和用量都是示例或估算。
