# 网页版贪吃蛇游戏

这是一个使用 HTML、CSS 和 JavaScript 实现的经典贪吃蛇游戏。

## 游戏特性

- 经典贪吃蛇玩法
- 使用方向键控制蛇的移动
- 分数统计
- 随着分数增加，游戏速度会逐渐加快
- 响应式设计，支持移动端

## 部署到 Vercel

点击下面的按钮即可一键部署到 Vercel：

[![Deploy to Vercel](https://vercel.com/button)](https://vercel.com/import/project?template=https://github.com/mycat323/snake-game/tree/main/web-version)

### 手动部署步骤

1. 访问 [Vercel](https://vercel.com/)
2. 登录并点击 "New Project"
3. 选择 "Import Git Repository"
4. 输入你的 GitHub 仓库地址：`https://github.com/mycat323/snake-game`
5. 在 "Root Directory" 中选择 `/web-version` 文件夹
6. 点击 "Deploy"

## 如何游玩

- 使用键盘上的方向键控制蛇的移动方向
- 吃到红色的食物可以增加分数
- 每增加50分，游戏速度会加快
- 避免碰到墙壁或自己的身体
- 按空格键可以暂停/继续游戏

## 项目结构

```
web-version/
├── index.html    # 主游戏文件
└── README.md     # 本说明文件
```

## 技术栈

- HTML5
- CSS3
- JavaScript (ES6)
- 使用 CSS Grid 实现游戏网格

## 作者

基于原版 Python 贪吃蛇游戏改编