markdown
# 液态玻璃（Liquid Glass）设计规范 v1.0
适用于 375×812 pt（物理 1125×2436 px @3x）的移动 App 原型开发

## 1. 核心视觉参数（逻辑像素，CSS 直接使用）

| 属性 | 推荐值 | 说明 |
| :--- | :--- | :--- |
| 背景模糊 | `backdrop-filter: blur(20px)` | 标准玻璃模糊半径 |
| 背景颜色（浅色模式） | `rgba(255, 255, 255, 0.7)` 或 `rgba(255, 255, 255, 0.85)` | 白色玻璃质感 |
| 背景颜色（深色模式） | `rgba(0, 0, 0, 0.65)` | 深色玻璃质感 |
| 边框 | `1px solid rgba(255,255,255,0.3)` | 玻璃边缘高光 |
| 阴影 | `0 8px 20px rgba(0,0,0,0.08)` | 轻微悬浮感 |
| 圆角（大组件） | `24px` | 如底部标签栏、大卡片 |
| 圆角（小组件） | `12px` | 如按钮、搜索栏 |
| 内边距 | 横向 `16px`，纵向 `12px` | 保证内容呼吸空间 |

> ⚠️ **性能提示**：`backdrop-filter` 有一定性能开销，避免在滚动列表的每一个 item 上使用。

## 2. 典型组件 CSS 实现

### 2.1 底部标签栏（Tab Bar）
```css
.tab-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  height: 83px; /* 含底部安全区 */
  background: rgba(255, 255, 255, 0.75);
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border-top: 0.5px solid rgba(255, 255, 255, 0.3);
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.02);
  display: flex;
  justify-content: space-around;
  align-items: center;
  padding-bottom: env(safe-area-inset-bottom, 0);
}
2.2 顶部导航栏（状态栏 + 标题栏）
css
.header {
  position: sticky;
  top: 0;
  z-index: 10;
  background: rgba(255, 255, 255, 0.72);
  backdrop-filter: blur(20px);
  border-bottom: 0.5px solid rgba(0, 0, 0, 0.05);
}
.status-bar {
  height: 44px; /* 适用于 375×812 外壳 */
}
.title-bar {
  height: 44px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 17px;
  font-weight: 600;
}
2.3 卡片 / 弹窗（Modal）
css
.card {
  background: rgba(255, 255, 255, 0.85);
  backdrop-filter: blur(24px);
  border-radius: 24px;
  border: 1px solid rgba(255, 255, 255, 0.4);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
  padding: 20px 16px;
}
2.4 搜索栏（Search Bar）
css
.search-bar {
  background: rgba(255, 255, 255, 0.7);
  backdrop-filter: blur(16px);
  border-radius: 30px;
  height: 36px;
  padding: 0 12px;
  border: 0.5px solid rgba(255,255,255,0.5);
  font-size: 16px;
}
3. 使用范围决策树（给开发智能体）
场景	是否使用液态玻璃	备注
底部固定栏（Tab Bar / 工具栏）	✅ 推荐	必须保证与内容区视觉区分
顶部导航栏	✅ 推荐	滚动时模糊效果明显
浮层 / 底部动作表	✅ 强烈推荐	增强层级感
卡片（列表卡片、商品卡片）	⚠️ 谨慎	仅在背景颜色复杂的页面使用；纯色背景不必要
按钮（普通操作按钮）	❌ 避免	纯色 + 微投影更清晰
主要 CTA 按钮（购买/提交）	❌ 禁止	会降低可识别性和点击欲望
输入框 / 文本域	✅ 可选	建议配合浅色背景
大量文字列表（设置页、聊天记录）	❌ 禁止	长时间阅读易疲劳，滚动性能差
多个玻璃层叠	❌ 禁止	例如玻璃弹窗内再放玻璃卡片 → 视觉噪音
4. 深色模式适配
css
@media (prefers-color-scheme: dark) {
  .glass {
    background: rgba(0, 0, 0, 0.65);
    border-color: rgba(255, 255, 255, 0.2);
    color: #fff;
  }
  .glass {
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
  }
}
5. 性能与兼容性注意事项
优先使用 backdrop-filter，而不是 filter: blur()（后者会模糊内部内容）。

低端设备降级：不支持 backdrop-filter 时，回退为 background: rgba(255,255,255,0.95)。

避免在滚动视图中高频重绘：不要在长列表的每个 item 上使用 backdrop-filter。

will-change 优化：对动态变化的玻璃容器可添加 will-change: backdrop-filter;，但不要滥用。

文本对比度：确保玻璃层上的文字满足 WCAG AA（对比度 ≥ 4.5:1）。

6. 设计标注示例（直接给开发）
底部导航栏（液态玻璃）
尺寸：宽 375pt，高 83pt（含底部安全区 34pt）
背景：rgba(255,255,255,0.75) + backdrop-filter: blur(20px)
上边框：0.5px rgba(255,255,255,0.3)
圆角：0
阴影：0 -2px 8px rgba(0,0,0,0.02)
图标：24×24pt，垂直偏移 -4pt（视觉居中）
标签文字：10pt SF Pro Text，常规，深灰色 #1C1C1E

7. 原型图布局标注（375×812 外壳）
text
[状态栏]  y=0, h=44pt, 透明无模糊（仅黑色文字/图标）
[标题栏]  y=44, h=44pt, 玻璃背景 blur(20px), 白色0.72不透明度
[内容区]  y=88 开始，滚动时标题栏保持玻璃效果
[底部栏]  y=812-83, h=83pt, 固定位置，玻璃背景 blur(20px)
版本：1.0
适用平台：iOS / Web 移动端
设计基准：逻辑分辨率 375×812 pt，物理分辨率 1125×2436 px（@3x）