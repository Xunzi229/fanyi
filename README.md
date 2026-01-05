# Alfred 5 自动翻译插件

这是一个为 Alfred 5 设计的自动翻译插件，支持中英互译、自动语言检测、多选项展示、一键复制粘贴以及语音朗读。

## 功能特性
- **自动检测**: 输入中文自动翻译为英文，输入非中文自动翻译为中文。
- **多选项支持**: 提供主要翻译、备选翻译和原文选项。
- **一键粘贴**: 回车即可将翻译结果复制并粘贴到当前活跃应用。
- **语音朗读**: 按住 `Shift` + `回车` 即可朗读单词/句子。
- **网页预览**: 按住 `Shift` 键（不回车）或点击右侧箭头可触发 Quick Look 预览有道词典。
- **单元测试**: 包含完善的逻辑测试。

## 文件说明
- `translate.py`: Alfred 插件入口，负责输出 JSON。
- `utils.py`: 核心逻辑，包括语言检测和翻译接口调用。
- `test_translate.py`: 单元测试文件。

## Alfred 配置步骤

### 1. 基础配置
1. **创建 Workflow**: 打开 Alfred 偏好设置 -> Workflows -> 点击左下角 `+` -> `Blank Workflow`。
2. **添加 Script Filter**: 在画布右键 -> `Inputs` -> `Script Filter`。
   - **Keyword**: `fy`
   - **Language**: `/usr/bin/python3`
   - **Script**: `/usr/bin/python3 translate.py "{query}"`

### 2. 实现复制粘贴 (回车触发)
1. 从 `Script Filter` 节点拉出一条线。
2. 选择 `Utilities` -> `Conditional` (可选，用于区分普通回车和 Shift 回车，或者直接连两个)。
3. **推荐做法**: 添加一个 `Utilities` -> `Filter`。
   - 配置 Filter 仅通过 `action` 变量不等于 `speak` 的情况。
4. 连接到 `Outputs` -> `Copy to Clipboard`。
   - **勾选**: `Automatically paste to frontmost app`。

### 3. 实现语音朗读 (Shift + 回车触发)
1. 从 `Script Filter` 节点再拉出一条线。
2. 添加一个 `Utilities` -> `Filter`。
   - 配置 Filter 仅通过 `action` 变量等于 `speak` 的情况。
3. 连接到 `Actions` -> `Run Script`。
   - **Script**:
     ```bash
     say -v "$voice" "$1"
     ```

### 4. 部署代码
- 右键工作流 -> `Open in Finder`。
- 将 `translate.py` 和 `utils.py` 放入该目录。

## 运行测试
在终端运行：
```bash
python3 test_translate.py
```

## 依赖
- Python 3.x
- 网络连接
- macOS 系统 `say` 命令 (原生支持)
