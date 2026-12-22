# 买菜刚刚好（临时名）

把抖音、小红书上想吃的教程收成自己的菜单，再按几天一轮规划：做哪几道、买多少，让生鲜至少用掉 90%。

现在只有预览图，还没有程序代码。

![预览图](design/preview/all.png)

- 可点击的预览：<https://claude.ai/artifact/FaFkvsKoLxuoWbGMiVNouL>（默认只有所有者能打开）
- `docs/product.md`：产品思路和待定问题
- `design/build.py`：生成界面文件到 `design/project/`
- `design/render.mjs`：渲染总图到 `design/preview/all.png`；`node render.mjs Pick` 只渲染一屏
- `design/gen_images.py`：生成 `design/img/` 里的插图

以上命令都在 `design/` 里运行。图里的菜谱、价格和用量都是示例。
