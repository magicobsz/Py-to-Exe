# Py to Exe 打包工具

一个带有图形用户界面的Python应用程序，可以轻松将Python脚本打包成可执行文件(EXE)，支持自定义图标和窗口标题。

![Python](https://img.shields.io/badge/Python-3.6%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)

## 功能特点

- 🖼️ 直观的图形用户界面
- 📁 轻松选择Python文件进行打包
- 🎯 自定义输出EXE文件的名称
- 🖼️ 支持自定义应用程序图标(.ico格式)
- 📝 可设置应用程序窗口标题
- ⚙️ 灵活的打包选项：
  - 打包为单个文件或文件夹形式
  - 选择是否显示控制台窗口
- 📊 实时打包进度显示和日志输出

## 安装要求

### 系统要求
- Windows 7/8/10/11
- Python 3.6 或更高版本

### 安装依赖
在运行此工具前，请确保安装了PyInstaller：
```bash
pip install pyinstaller
```

# 快速开始

### 基本使用
1. 运行程序：
   ```
   py打包工具.exe
   ```

2. 在GUI界面中：
   - 点击"浏览"按钮选择要打包的Python文件
   - 设置输出的EXE文件名
   - (可选) 设置窗口标题
   - (可选) 选择图标文件(.ico格式)
   - 选择打包选项：
     - ☑️ 打包为单个文件：将所有依赖打包到一个EXE中
     - ☑️ 显示控制台窗口：决定运行时是否显示控制台
   - 点击"开始打包"按钮

3. 等待打包完成，EXE文件将生成在项目目录下的`dist`文件夹中



### 自定义开发
如果您想扩展此工具的功能，可以修改以下部分：
- 在`create_widgets()`方法中添加新的UI控件
- 在`convert_to_exe()`方法中添加新的PyInstaller参数
- 修改样式和布局以改善用户体验

## 常见问题

### Q: 打包后的EXE文件很大怎么办？
A: 这是正常的，因为PyInstaller会将Python解释器和所有依赖项打包进去。您可以使用UPX压缩来减小文件大小。

### Q: 打包过程失败怎么办？
A: 检查日志输出中的错误信息，常见原因包括：
- 缺少依赖包
- Python脚本中有语法错误
- 图标文件格式不正确

### Q: 支持跨平台打包吗？
A: 此工具主要针对Windows平台，但PyInstaller本身支持Linux和macOS。您可以在相应平台上运行此工具进行打包。

### Q: 如何为我的应用创建图标？
A: 您可以使用在线工具或专业软件将PNG/JPG图像转换为ICO格式，推荐尺寸为256x256像素。

## 贡献指南

欢迎提交Issue和Pull Request来改进这个项目！

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 更新日志

### v1.0.0 (20255-11-22)
- 初始版本发布
- 基本打包功能
- 自定义图标和标题支持



---

⭐ 如果这个项目对您有帮助，请给我们一个星标！
