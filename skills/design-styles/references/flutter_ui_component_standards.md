# Flutter UI 组件编写规范
> 版本：1.0.0  
> 适用范围：Flutter iOS / Android 项目  
> 设计参考：Flutter Shadcn UI（mariuti.com/flutter-shadcn-ui）  
> 文档定位：团队组件库、业务组件与 AI Coding 的统一工程规范

---

## 1. 目标与原则

本规范借鉴 Flutter Shadcn UI 的设计体系：语义化主题、可组合组件、清晰的变体、统一的状态反馈，以及尽量少的隐式样式。它不是要求项目必须依赖 `shadcn_ui`，而是将其设计方法转化为可落地的 Flutter 工程标准。

### 1.1 核心目标

- 让同类 UI 在不同页面保持一致。
- 让组件 API 易懂、可组合、可测试。
- 将视觉决策集中到 Design Tokens 和 Theme，避免散落硬编码。
- 让业务页面关注业务，不重复实现基础交互。
- 让 AI 生成的代码遵守既有架构，而不是自行发明风格。

### 1.2 必须遵循的原则

1. **语义优先**：使用 `primary`、`surface`、`destructive` 等语义，不直接依赖某个页面的颜色值。
2. **组合优先**：优先通过组合现有基础组件构建复杂组件，避免巨型万能组件。
3. **默认安全**：提供合理默认值；危险操作必须明确表达并二次确认。
4. **状态完整**：考虑 loading、disabled、error、empty、selected、focused 等状态。
5. **可访问**：支持屏幕阅读器、足够触控尺寸、动态字体和键盘操作。
6. **跨平台一致**：视觉体系统一，平台行为尊重 iOS / Android 的交互习惯。
7. **向后兼容**：公共组件 API 变更需评估影响，避免无计划破坏调用方。

---

## 2. 技术与依赖约定

### 2.1 基本约定

- 使用项目锁定的 Flutter / Dart SDK 版本。
- 遵守项目现有状态管理、路由、网络和依赖注入方案。
- 组件层不得直接请求后端、读取全局业务数据或执行页面导航决策。
- 不因单个组件随意增加第三方依赖；新增依赖需说明必要性、维护情况和包体影响。
- 若项目采用 `shadcn_ui`，优先使用其现有组件与主题能力；不要再造一套外观相同但行为不同的组件。

### 2.2 Shadcn UI 使用原则

官方文档提供 `ShadApp`、`ShadThemeData`、`ShadColorScheme`、`ShadTextTheme`，并支持与 Material / Cupertino 组件共存。

- 统一在应用入口配置主题，不在页面内重复初始化主题。
- 使用 `ShadTheme.of(context)` 读取 Shadcn 主题。
- 使用 `Theme.of(context)` 读取 Material 主题。
- 修改主题时优先使用 `copyWith` 或主题数据扩展，避免覆盖默认主题造成样式丢失。
- `shadcn_ui` 的具体 API 以项目锁定版本为准；升级前检查 breaking changes。
- 不要仅为了“看起来像 Shadcn”而同时引入多套按钮、输入框和弹窗实现。

安装示例（仅当项目决定采用该依赖时）：

```bash
flutter pub add shadcn_ui
```

---

## 3. 组件分层与职责

建议按以下层次组织：

| 层级 | 目录示例 | 职责 | 示例 |
|---|---|---|---|
| Design Tokens | `core/theme/tokens/` | 颜色、间距、圆角、字体、阴影 | `AppColors`, `AppSpacing` |
| Theme | `core/theme/` | Light/Dark 主题、组件主题 | `AppTheme`, `ThemeExtension` |
| Primitive | `shared/widgets/primitives/` | 最小视觉与交互单元 | `AppButton`, `AppTextField` |
| Composite | `shared/widgets/components/` | 多个基础组件组合 | `SearchField`, `UserTile` |
| Feature | `features/<feature>/widgets/` | 仅服务某业务域的组件 | `OrderStatusPanel` |
| Page | `features/<feature>/pages/` | 页面布局、状态装配、导航 | `OrderDetailPage` |

### 3.1 组件放置判断

- 至少两个业务模块会复用，且语义稳定：考虑放入 `shared`。
- 只服务一个业务域：放在该 feature 内。
- 仅仅代码相似但语义不同：不要强行抽象。
- 页面专属布局：留在页面，不要为了减少几行代码创建公共组件。

### 3.2 职责边界

组件可以负责：
- 展示数据、收集用户输入。
- 管理自身短生命周期 UI 状态（如展开/收起、动画）。
- 通过 callback / controller 向外报告用户行为。

组件不应该负责：
- 调用业务 Repository 或 API。
- 直接读写用户、订单等全局业务状态。
- 自行决定跨模块跳转。
- 保存业务规则或权限判断。
- 在 `build` 中执行副作用。

---

## 4. Design Tokens 规范

所有视觉基础值必须集中管理。以下数值是项目起始建议，可按产品视觉统一调整；一旦确定，不允许在业务页面随意创造新刻度。

### 4.1 间距

建议使用 4pt 基准：

| Token | 值 | 常见用途 |
|---|---:|---|
| `xs` | 4 | 图标与文字微间距 |
| `sm` | 8 | 紧凑元素间距 |
| `md` | 12 | 表单内部间距 |
| `lg` | 16 | 卡片内边距、常规布局 |
| `xl` | 24 | 区块间距 |
| `2xl` | 32 | 页面分组间距 |
| `3xl` | 48 | 大区块留白 |

禁止在相邻组件中随意使用 13、19、27 等无设计依据的数值。特殊尺寸必须有明确原因并沉淀为 token。

### 4.2 圆角

建议定义统一圆角层级：

- `none`: 0
- `sm`: 6
- `md`: 8
- `lg`: 12
- `xl`: 16
- `2xl`: 20
- `full`: 999

按钮、输入框、卡片、弹窗应有一致的圆角语言，不要每个组件单独决定。

### 4.3 颜色语义

至少定义以下语义色，并提供 Light / Dark 两套值：

- `background`：页面背景
- `foreground`：主要文字
- `card` / `cardForeground`：卡片表面与文字
- `popover` / `popoverForeground`：浮层表面与文字
- `primary` / `primaryForeground`：主要操作
- `secondary` / `secondaryForeground`：次要操作
- `muted` / `mutedForeground`：弱化背景与文字
- `accent` / `accentForeground`：悬停、选中等强调
- `destructive` / `destructiveForeground`：危险操作
- `border`：边框
- `input`：输入框边框
- `ring`：焦点环
- `success`、`warning`、`info`：业务状态扩展色

规则：
- 不允许在组件内部直接写 `Color(0xFF...)`，除非该值本身就是 token 定义。
- 文字与背景必须满足可读性对比度；普通文字建议至少 4.5:1。
- Dark Theme 不能简单地把白色和黑色互换，应独立校准层级、边框和文字对比度。
- 状态不能只靠颜色表达，还要有图标、文字或形态辅助。

### 4.4 字体层级

建议统一命名语义，而不是页面各自设置字号：

| 语义 | 建议字号 | 用途 |
|---|---:|---|
| `display` | 32 | 极少量主视觉标题 |
| `h1` | 28 | 页面主标题 |
| `h2` | 24 | 一级区块标题 |
| `h3` | 20 | 卡片/模块标题 |
| `h4` | 18 | 小节标题 |
| `body` | 16 | 正文 |
| `bodySmall` | 14 | 辅助正文 |
| `label` | 14 | 表单标签 |
| `caption` | 12 | 时间、说明、辅助信息 |

- 默认正文建议 14–16sp。
- 通过 `TextTheme` / `ShadTextTheme` 管理字体样式。
- 不允许在业务组件中重复定义相同语义的 `TextStyle`。
- 支持系统字体缩放；避免固定高度导致大字体裁切。
- 中文、英文、数字混排需检查字重和行高。

### 4.5 阴影与层级

优先通过背景色、边框和层级区分容器。阴影只用于表达浮起层级，例如 Dialog、Menu、浮动操作面板。避免大面积重阴影、彩色阴影和无意义渐变。

---

## 5. 组件 API 设计规范

### 5.1 命名

- 公共组件使用项目统一前缀，例如 `AppButton`、`AppTextField`。
- 业务组件使用业务语义，例如 `OrderSummaryCard`。
- Dart 类型使用 `UpperCamelCase`；变量和参数使用 `lowerCamelCase`。
- 布尔参数使用 `is`、`has`、`show`、`enable` 等清晰前缀。
- 回调使用 `on` 前缀，例如 `onPressed`、`onChanged`、`onSubmitted`。

### 5.2 参数设计

- 公共参数尽量使用命名参数。
- 必需参数使用 `required`。
- 有合理默认行为的参数提供默认值。
- 不要用多个互相冲突的 bool 表达一个状态；使用 enum。
- 不要暴露内部实现细节（例如内部动画 Controller、私有布局开关）。
- 支持 `Key? key`，并在构造函数中使用 `super.key`。
- 对可选内容优先提供 `Widget?` 插槽，如 `leading`、`trailing`、`footer`。
- 复杂配置使用不可变配置类，不要让构造函数出现十几个零散参数。

推荐：

```dart
enum AppButtonVariant {
  primary,
  secondary,
  outline,
  ghost,
  destructive,
}

enum AppButtonSize {
  sm,
  md,
  lg,
}

class AppButton extends StatelessWidget {
  const AppButton({
    super.key,
    required this.onPressed,
    required this.child,
    this.variant = AppButtonVariant.primary,
    this.size = AppButtonSize.md,
    this.isLoading = false,
    this.isExpanded = false,
    this.leading,
    this.trailing,
  });

  final VoidCallback? onPressed;
  final Widget child;
  final AppButtonVariant variant;
  final AppButtonSize size;
  final bool isLoading;
  final bool isExpanded;
  final Widget? leading;
  final Widget? trailing;

  @override
  Widget build(BuildContext context) {
    // 从 Theme / Tokens 获取样式；此处仅展示 API 结构。
    return const SizedBox.shrink();
  }
}
```

### 5.3 状态表达

- `onPressed == null` 应有明确 disabled 语义。
- Loading 时防止重复提交，并明确是否保留按钮宽度。
- Error 状态应包含可理解的错误信息，不只改变边框颜色。
- Selected 状态必须有可访问的语义标识。
- 不允许使用 `isLoading`、`isDisabled` 等参数组合出互相矛盾的状态；优先定义清晰的状态优先级。

---

## 6. 基础组件规范

每个基础组件至少定义：用途、变体、尺寸、交互状态、无障碍语义、测试用例。

### 6.1 Button

推荐变体：
- `primary`：页面最主要操作，每个操作区域原则上只突出一个。
- `secondary`：次要操作。
- `outline`：有边界的弱强调操作。
- `ghost`：低强调操作。
- `destructive`：删除、撤销等危险操作。
- `link`：文本链接式操作。

要求：
- 必须支持 disabled、loading。
- 支持可选 leading / trailing icon。
- 点击热区建议至少 44×44 logical pixels。
- Loading 时避免连续触发回调。
- 仅图标按钮必须提供 tooltip / semantic label。
- 不要用颜色以外的方式缺失操作语义。

### 6.2 TextField / Input

要求：
- 支持 label、placeholder、helperText、errorText。
- 支持 prefix / suffix / leading / trailing。
- 明确键盘类型、文本输入动作、输入格式化和长度限制。
- 密码框支持显隐切换，且不丢失光标位置。
- 表单验证错误应靠近字段显示。
- `TextEditingController` 和 `FocusNode` 的创建、监听、释放必须有明确所有者。
- 不要在每次 `build` 时创建 Controller。

### 6.3 Card

要求：
- 通过语义区分默认、可点击、选中、禁用等形态。
- 可点击卡片必须提供完整触控区域和反馈。
- 内容区布局由调用方组合，基础 Card 不应内置业务字段。
- 不要把 Card 当作所有页面容器的默认解法。

### 6.4 Dialog / AlertDialog

要求：
- 仅用于需要用户立即关注或决策的内容。
- 标题、正文、主操作、取消操作的层级清晰。
- 危险操作必须明确说明后果。
- 支持系统返回键 / 点击外部关闭策略，并由业务明确配置。
- 异步提交时展示 loading，避免重复提交。
- 内容过长时使用可滚动布局，不能溢出屏幕。

### 6.5 Sheet / Drawer

- 用于承载补充任务、筛选、详情或临时操作。
- 明确是否可拖动、是否可关闭、是否允许点击遮罩关闭。
- 底部 Sheet 需要考虑键盘、安全区和小屏高度。
- 不要将完整页面简单塞进 Sheet，导致导航层级混乱。

### 6.6 Badge / Alert / Toast

- Badge 用于短状态或分类，不承担长说明。
- Alert 用于页面内持续可见的重要提示。
- Toast / Snackbar 用于短暂反馈，不承载必须阅读的关键内容。
- 错误提示应说明发生了什么以及用户可以做什么。
- 不要连续弹出多个 Toast；相同事件应合并或去重。

### 6.7 Checkbox / Radio / Switch / Slider

- Checkbox：多选、独立开关型选择。
- Radio：互斥选项。
- Switch：立即生效的设置开关；若需要提交表单，优先考虑 Checkbox。
- Slider：连续或离散数值范围。
- 每个控件必须有 label、当前值和 disabled 状态。
- 点击文字区域也应能触发选择。
- 触控区域应大于可见图形本身。

### 6.8 Select / Dropdown / Popover / Menu

- 明确选中值、空值、加载、无选项、禁用状态。
- 长列表提供搜索或分组能力。
- 弹层需处理屏幕边缘、滚动、键盘和焦点。
- 选择完成后及时关闭弹层，除非是多选场景。
- 菜单项需要区分普通操作、危险操作和禁用操作。

### 6.9 Tabs / Accordion / Breadcrumb

- Tabs 适用于同级内容切换，不应用于跨流程导航。
- Accordion 标题必须能表达展开内容。
- Breadcrumb 只展示真实导航层级，当前项不可伪装成可点击链接。
- 状态变化需支持键盘和辅助技术。

### 6.10 Avatar / Progress / Skeleton / Empty State

- Avatar 图片加载失败时提供稳定 fallback。
- Progress 必须表达确定或不确定进度，不可伪造百分比。
- Skeleton 结构应尽量匹配真实内容，避免布局跳动。
- Empty State 应说明当前为空的原因，并在合适时提供下一步操作。

---

## 7. 组件状态矩阵

公共交互组件在设计和测试时至少检查以下状态：

| 状态 | Button | Input | Select | Card |
|---|---|---|---|---|
| Default | 正常可操作 | 可输入 | 可打开 | 正常展示 |
| Hover | 桌面端反馈 | 桌面端反馈 | 桌面端反馈 | 桌面端反馈 |
| Focus | 焦点环 | 焦点环 | 焦点环 | 可聚焦时显示 |
| Pressed | 按压反馈 | — | 触发反馈 | 点击反馈 |
| Disabled | 不可操作 | 不可编辑 | 不可打开 | 不可交互 |
| Loading | 防重复提交 | — | 可显示加载 | 可显示局部加载 |
| Error | 通常不适用 | 错误文案 | 加载/校验错误 | 业务错误由内容表达 |
| Selected | — | 文本选中 | 当前选项 | 选中边框/标记 |

移动端没有 hover 时，不要为了矩阵而模拟 hover；重点保证 pressed、focus、disabled 等真实状态。

---

## 8. 响应式与跨平台规范

### 8.1 响应式

- 不以固定屏幕宽度假设所有设备。
- 优先使用 `LayoutBuilder`、`MediaQuery`、约束布局和弹性布局。
- 页面内容设置合理最大宽度，避免平板横屏时行宽过长。
- 小屏设备检查键盘弹出、横屏、安全区和系统字体放大。
- 避免使用大量固定高度；文本内容应允许自然增长。

### 8.2 iOS / Android

- 统一组件视觉语言，但遵守平台系统行为。
- 返回手势、状态栏、安全区、键盘、权限弹窗应按平台验证。
- 需要平台差异时，通过明确的适配层处理，不在业务组件中堆叠 `Platform.isIOS`。
- 不要为了“原生感”导致同一组件在不同平台 API 完全不同。

### 8.3 国际化

- 所有用户可见文案必须走项目 i18n。
- 不在组件内拼接句子或硬编码中文。
- 日期、时间、数字、货币使用本地化格式化。
- 检查长文案、复数、RTL（如产品支持）和中英文混排。
- 图标旁的文字不能被截断到无法理解。

---

## 9. 动画与交互反馈

- 动画用于解释状态变化，不用于装饰性干扰。
- 优先使用 Flutter 内置动画组件；复杂动画再引入依赖。
- 动画时长建议：微交互 100–180ms，常规过渡 180–300ms；按实际体验调整。
- 动画必须可在减少动态效果设置下适当弱化或关闭。
- 避免在 `build` 中启动动画、请求或定时任务。
- 动画结束、页面销毁时正确释放资源。
- 手势冲突需明确优先级，避免嵌套滚动与拖动组件互相抢事件。

---

## 10. 性能规范

- `build` 必须保持轻量、可重复调用且无副作用。
- 能使用 `const` 的地方尽量使用 `const`。
- 列表优先使用 `ListView.builder` / `SliverList` 等惰性构建。
- 避免在 `build` 中进行排序、复杂映射、JSON 解析和大规模计算。
- 合理使用 `RepaintBoundary`，不要无依据地到处添加。
- 图片必须有尺寸约束、加载占位和错误 fallback。
- 避免不必要的深层嵌套、重复 rebuild 和大范围状态监听。
- 组件不得持有不必要的全局单例或长期资源。

---

## 11. 状态管理与数据流

- 基础 UI 组件只管理局部 UI 状态，不绑定具体状态管理框架。
- 页面 / Feature 层负责将业务状态转换为组件参数。
- 用户交互通过 callback、ValueChanged 或明确的 Controller API 向外传递。
- 单向数据流优先：外部传入 value，组件回调变更意图。
- 对受控组件，外部 value 是唯一事实来源；不要内部再维护一份长期不一致的副本。
- 对非受控组件，必须明确初始值和重置行为。
- 不允许 UI 组件直接调用 Repository、HTTP Client 或数据库。

示例：

```dart
class AppSwitch extends StatelessWidget {
  const AppSwitch({
    super.key,
    required this.value,
    required this.onChanged,
    this.enabled = true,
  });

  final bool value;
  final ValueChanged<bool>? onChanged;
  final bool enabled;

  @override
  Widget build(BuildContext context) {
    // 组件只负责展示和转发交互。
    return Switch(
      value: value,
      onChanged: enabled ? onChanged : null,
    );
  }
}
```

---

## 12. 文件与代码组织

推荐结构：

```text
lib/
  core/
    theme/
      app_theme.dart
      app_color_scheme.dart
      app_text_theme.dart
      app_tokens.dart
    extensions/
  shared/
    widgets/
      primitives/
        app_button.dart
        app_text_field.dart
        app_card.dart
        app_badge.dart
      components/
        app_search_field.dart
        app_empty_state.dart
        app_confirm_dialog.dart
  features/
    profile/
      pages/
      widgets/
      controllers/
      models/
```

规则：
- 一个文件优先只放一个主要公共 Widget。
- 文件名使用 `snake_case.dart`。
- 公共组件构造函数放在类定义前部，字段清晰分组。
- 私有辅助 Widget 使用 `_` 前缀；若被多处复用则考虑独立组件。
- 避免为了拆分而拆分：抽取应提升可读性、复用性或测试性。
- 公共组件通过统一 barrel file 导出时，避免循环依赖。

---

## 13. 文档要求

每个公共组件都应提供简短文档，至少包括：

1. 组件用途和不适用场景。
2. 主要参数及默认值。
3. 可用变体与尺寸。
4. 交互状态说明。
5. 最小使用示例。
6. 无障碍注意事项。
7. 需要调用方负责的资源生命周期。

组件注释应解释“为什么”，不要重复代码已经表达的内容。

---

## 14. 测试与验收

### 14.1 必须测试

- 默认样式与主要变体。
- disabled / loading / error / selected 等状态。
- 点击、输入、选择、回调是否正确。
- 长文本、大字体和窄屏布局。
- Light / Dark Theme。
- 资源释放（Controller、FocusNode、AnimationController 等）。
- 关键语义标签和辅助技术可读性。

### 14.2 测试类型

- Unit Test：纯逻辑、格式化、状态转换。
- Widget Test：渲染、交互、状态、布局。
- Golden Test：视觉回归，适合稳定的基础组件。
- Integration Test：关键业务流程和跨页面行为。

### 14.3 PR 验收清单

- [ ] API 命名清晰，无冲突参数。
- [ ] 样式来自 Theme / Tokens，无散落硬编码。
- [ ] Light / Dark Theme 表现正确。
- [ ] 默认、禁用、加载、错误等状态完整。
- [ ] 小屏、横屏、大字体无明显溢出。
- [ ] 支持必要的语义标签和触控尺寸。
- [ ] 没有在 build 中执行副作用。
- [ ] Controller / FocusNode 等资源正确释放。
- [ ] 有 Widget Test，必要时补充 Golden Test。
- [ ] 文档和示例已更新。
- [ ] 没有引入不必要的依赖或破坏现有 API。

---

## 15. AI Coding 强制约束

将以下约束作为 Codex、Cursor、Claude Code 等 AI 编码工具的项目指令：

1. 编写 UI 前先阅读本规范和项目现有 Theme、Tokens、组件目录。
2. 优先复用现有组件；禁止在页面内重复实现已有基础组件。
3. 不得擅自引入新的颜色、字号、间距、圆角刻度。
4. 不得擅自新增 UI、状态管理或图标依赖。
5. 不得改变项目既有状态管理、路由和目录架构。
6. 新增公共组件必须有清晰 API、状态覆盖和 Widget Test。
7. 业务组件不得直接访问网络、数据库或全局业务服务。
8. 所有用户文案必须国际化，不得硬编码。
9. 必须检查 Light / Dark、窄屏、大字体和 loading / error / empty 状态。
10. 修改已有组件时优先保持 API 向后兼容；如需破坏性变更，先说明影响范围。
11. 不允许为了通过测试而删除或弱化原有测试。
12. 完成后汇报：新增/修改文件、组件 API、测试结果、未覆盖风险。

### AI 任务提示词模板

```text
请按照项目中的 Flutter UI 组件编写规范实现本次需求。

开始前：
1. 阅读组件规范、Theme/Tokens 和相似组件。
2. 确认是否已有可复用组件。
3. 遵循现有目录、状态管理和命名约定。

实现要求：
1. 样式必须来自 Theme/Tokens。
2. 覆盖 default、disabled、loading、error、selected 等适用状态。
3. 支持 Light/Dark Theme、响应式和国际化。
4. 组件不得直接访问 API、Repository 或全局业务状态。
5. 添加必要的 Widget Test。

完成后：
1. 运行格式化、静态分析和相关测试。
2. 汇报变更文件、组件 API、测试结果和遗留问题。
3. 不要擅自引入依赖或修改无关代码。
```

---

## 16. 推荐组件建设顺序

建议按使用频率和依赖关系逐步建设，不要一开始就追求组件数量：

**第一阶段：设计基础**
- Color Scheme / Theme
- Typography
- Spacing / Radius / Elevation
- Icon 规范

**第二阶段：基础交互**
- Button / IconButton
- TextField / TextArea
- Checkbox / Radio / Switch
- Badge / Separator

**第三阶段：容器与反馈**
- Card / Alert
- Dialog / Sheet / Popover
- Toast / Tooltip
- Skeleton / Empty State / Progress

**第四阶段：组合组件**
- SearchField
- FormField
- ListTile
- ConfirmDialog
- FilterPanel
- SectionHeader

**第五阶段：业务组件**
- 只在多个页面出现且语义稳定时抽取。
- 业务规则留在 Feature 层，组件只负责呈现与交互。

---

## 17. 参考资料

- Flutter Shadcn UI 文档：https://mariuti.com/flutter-shadcn-ui/
- Flutter Shadcn UI AI 文档：https://mariuti.com/flutter-shadcn-ui/llms.txt
- Flutter 官方 Widget 目录：https://docs.flutter.dev/ui/widgets
- Flutter Accessibility：https://docs.flutter.dev/ui/accessibility
- Material 3：https://m3.material.io/

> 说明：本规范是基于参考项目的设计思想整理的工程规范，不是对 `shadcn_ui` 官方 API 的逐项复刻。具体 API、组件能力和依赖版本以项目实际锁定版本及官方文档为准。
