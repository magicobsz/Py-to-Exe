import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os
import subprocess
import sys
import threading

class PyToExeConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Py to Exe 打包工具")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # 设置样式
        self.style = ttk.Style()
        self.style.configure('TButton', font=('Arial', 10))
        self.style.configure('TLabel', font=('Arial', 10))
        self.style.configure('TEntry', font=('Arial', 10))
        
        # 变量
        self.py_file = tk.StringVar()
        self.icon_file = tk.StringVar()
        self.exe_name = tk.StringVar()
        self.window_title = tk.StringVar()
        self.onefile = tk.BooleanVar(value=True)
        self.console = tk.BooleanVar(value=False)
        
        self.create_widgets()
        
    def create_widgets(self):
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Python文件选择
        ttk.Label(main_frame, text="Python文件:").grid(row=0, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.py_file, width=50).grid(row=0, column=1, pady=5, padx=5)
        ttk.Button(main_frame, text="浏览", command=self.browse_py_file).grid(row=0, column=2, pady=5)
        
        # 输出名称
        ttk.Label(main_frame, text="EXE名称:").grid(row=1, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.exe_name, width=50).grid(row=1, column=1, pady=5, padx=5)
        
        # 窗口标题
        ttk.Label(main_frame, text="窗口标题:").grid(row=2, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.window_title, width=50).grid(row=2, column=1, pady=5, padx=5)
        
        # 图标文件选择
        ttk.Label(main_frame, text="图标文件:").grid(row=3, column=0, sticky=tk.W, pady=5)
        ttk.Entry(main_frame, textvariable=self.icon_file, width=50).grid(row=3, column=1, pady=5, padx=5)
        ttk.Button(main_frame, text="浏览", command=self.browse_icon_file).grid(row=3, column=2, pady=5)
        
        # 选项框架
        options_frame = ttk.LabelFrame(main_frame, text="打包选项", padding="10")
        options_frame.grid(row=4, column=0, columnspan=3, sticky=tk.W+tk.E, pady=10)
        
        ttk.Checkbutton(options_frame, text="打包为单个文件", variable=self.onefile).grid(row=0, column=0, sticky=tk.W, pady=2)
        ttk.Checkbutton(options_frame, text="显示控制台窗口", variable=self.console).grid(row=1, column=0, sticky=tk.W, pady=2)
        
        # 打包按钮
        ttk.Button(main_frame, text="开始打包", command=self.start_conversion).grid(row=5, column=0, columnspan=3, pady=20)
        
        # 进度条
        self.progress = ttk.Progressbar(main_frame, mode='indeterminate')
        self.progress.grid(row=6, column=0, columnspan=3, sticky=tk.W+tk.E, pady=5)
        
        # 日志文本框
        log_frame = ttk.LabelFrame(main_frame, text="打包日志", padding="5")
        log_frame.grid(row=7, column=0, columnspan=3, sticky=tk.W+tk.E+tk.N+tk.S, pady=10)
        
        self.log_text = tk.Text(log_frame, height=10, width=70)
        scrollbar = ttk.Scrollbar(log_frame, command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # 配置网格权重
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(7, weight=1)
        
    def browse_py_file(self):
        filename = filedialog.askopenfilename(
            title="选择Python文件",
            filetypes=[("Python文件", "*.py"), ("所有文件", "*.*")]
        )
        if filename:
            self.py_file.set(filename)
            # 自动设置EXE名称
            base_name = os.path.splitext(os.path.basename(filename))[0]
            self.exe_name.set(base_name)
    
    def browse_icon_file(self):
        filename = filedialog.askopenfilename(
            title="选择图标文件",
            filetypes=[("图标文件", "*.ico"), ("所有文件", "*.*")]
        )
        if filename:
            self.icon_file.set(filename)
    
    def log(self, message):
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def start_conversion(self):
        if not self.py_file.get():
            messagebox.showerror("错误", "请选择要打包的Python文件")
            return
        
        if not self.exe_name.get():
            messagebox.showerror("错误", "请输入EXE名称")
            return
        
        # 在新线程中执行打包过程
        thread = threading.Thread(target=self.convert_to_exe)
        thread.daemon = True
        thread.start()
    
    def convert_to_exe(self):
        self.progress.start()
        self.log("开始打包过程...")
        
        try:
            # 构建PyInstaller命令
            cmd = [sys.executable, "-m", "PyInstaller"]
            
            # 添加选项
            if self.onefile.get():
                cmd.append("--onefile")
            
            if not self.console.get():
                cmd.append("--noconsole")
            
            if self.window_title.get():
                cmd.extend(["--name", self.window_title.get()])
            
            if self.icon_file.get():
                cmd.extend(["--icon", self.icon_file.get()])
            
            # 添加Python文件
            cmd.append(self.py_file.get())
            
            self.log(f"执行命令: {' '.join(cmd)}")
            
            # 执行打包命令
            process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                universal_newlines=True
            )
            
            # 实时输出日志
            for line in process.stdout:
                self.log(line.strip())
            
            process.wait()
            
            if process.returncode == 0:
                self.log("打包成功完成!")
                messagebox.showinfo("成功", "打包完成!")
            else:
                self.log(f"打包失败，返回码: {process.returncode}")
                messagebox.showerror("错误", "打包失败，请查看日志获取详细信息")
                
        except Exception as e:
            self.log(f"发生错误: {str(e)}")
            messagebox.showerror("错误", f"打包过程中发生错误: {str(e)}")
        finally:
            self.progress.stop()

def main():
    # 检查是否安装了PyInstaller
    try:
        import PyInstaller
    except ImportError:
        print("错误: 未安装PyInstaller")
        print("请运行: pip install pyinstaller")
        return
    
    root = tk.Tk()
    app = PyToExeConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()