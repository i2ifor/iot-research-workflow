"""
MATLAB集成模块
支持多种方式调用MATLAB进行计算和仿真
"""

import os
import subprocess
import json
import numpy as np
from typing import Dict, List, Optional, Any
from pathlib import Path


class MATLABBridge:
    """MATLAB桥接类"""

    def __init__(self, matlab_path: str = None, data_dir: str = "../data/matlab"):
        """
        初始化MATLAB桥接

        Args:
            matlab_path: MATLAB可执行文件路径（可选）
            data_dir: 数据交换目录
        """
        self.matlab_path = matlab_path or self._find_matlab()
        self.data_dir = data_dir
        os.makedirs(data_dir, exist_ok=True)

    def _find_matlab(self) -> str:
        """自动查找MATLAB路径"""
        # 常见的MATLAB安装路径
        common_paths = [
            r"C:\Program Files\MATLAB\R2024a\bin\matlab.exe",
            r"C:\Program Files\MATLAB\R2023b\bin\matlab.exe",
            r"C:\Program Files\MATLAB\R2023a\bin\matlab.exe",
            r"C:\Program Files\MATLAB\R2022b\bin\matlab.exe",
            r"C:\Program Files\MATLAB\R2022a\bin\matlab.exe",
            r"C:\Program Files\MATLAB\R2021b\bin\matlab.exe",
            r"D:\MATLAB\R2024a\bin\matlab.exe",
            r"D:\MATLAB\R2023b\bin\matlab.exe",
            "/usr/local/MATLAB/R2024a/bin/matlab",
            "/usr/local/MATLAB/R2023b/bin/matlab",
        ]

        for path in common_paths:
            if os.path.exists(path):
                return path

        return None

    def is_available(self) -> bool:
        """检查MATLAB是否可用"""
        return self.matlab_path is not None and os.path.exists(self.matlab_path)

    def run_script(self, script_content: str, script_name: str = "temp_script.m") -> Dict:
        """
        运行MATLAB脚本

        Args:
            script_content: MATLAB脚本内容
            script_name: 脚本文件名

        Returns:
            运行结果
        """
        # 保存脚本文件
        script_path = os.path.join(self.data_dir, script_name)
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(script_content)

        # 尝试通过MATLAB Engine运行
        try:
            import matlab.engine
            eng = matlab.engine.start_matlab()
            eng.cd(self.data_dir, nargout=0)
            result = eng.run(script_name, nargout=0)
            eng.quit()
            return {"success": True, "method": "engine", "output": result}
        except ImportError:
            pass
        except Exception as e:
            pass

        # 尝试通过命令行运行
        if self.matlab_path:
            try:
                cmd = f'"{self.matlab_path}" -batch "run(\'{script_path}\')"'
                result = subprocess.run(
                    cmd, shell=True, capture_output=True, text=True, timeout=60
                )
                return {
                    "success": result.returncode == 0,
                    "method": "command_line",
                    "output": result.stdout,
                    "error": result.stderr
                }
            except Exception as e:
                return {"success": False, "error": str(e)}

        return {"success": False, "error": "MATLAB not available"}

    def save_data(self, data: Dict, filename: str = "data.json") -> str:
        """
        保存数据到文件（用于MATLAB读取）

        Args:
            data: 要保存的数据
            filename: 文件名

        Returns:
            文件路径
        """
        filepath = os.path.join(self.data_dir, filename)

        # 转换numpy数组为列表
        def convert(obj):
            if isinstance(obj, np.ndarray):
                return obj.tolist()
            elif isinstance(obj, dict):
                return {k: convert(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [convert(i) for i in obj]
            return obj

        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(convert(data), f, indent=2)

        return filepath

    def load_data(self, filename: str = "data.json") -> Dict:
        """
        从文件加载数据

        Args:
            filename: 文件名

        Returns:
            加载的数据
        """
        filepath = os.path.join(self.data_dir, filename)

        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)

    def generate_matlab_script(self, script_type: str, params: Dict = None) -> str:
        """
        生成MATLAB脚本

        Args:
            script_type: 脚本类型
            params: 参数字典

        Returns:
            生成的脚本内容
        """
        if params is None:
            params = {}

        if script_type == "sine_wave":
            freq = params.get("frequency", 1)
            duration = params.get("duration", 10)
            return f"""% 正弦波生成
t = 0:0.01:{duration};
y = sin(2 * pi * {freq} * t);

% 保存数据
data.t = t;
data.y = y;
save('sine_data.mat', 'data');

% 绘图
figure;
plot(t, y);
title('Sine Wave');
xlabel('Time (s)');
ylabel('Amplitude');
grid on;
saveas(gcf, 'sine_wave.png');
"""

        elif script_type == "fft":
            return f"""% FFT分析
% 读取数据
load('input_data.mat');

% 执行FFT
N = length(signal);
Y = fft(signal);
P2 = abs(Y/N);
P1 = P2(1:N/2+1);
P1(2:end-1) = 2*P1(2:end-1);
f = Fs*(0:(N/2))/N;

% 保存结果
fft_result.f = f;
fft_result.P1 = P1;
save('fft_result.mat', 'fft_result');

% 绘图
figure;
subplot(2,1,1);
plot(t, signal);
title('Signal');
subplot(2,1,2);
plot(f, P1);
title('FFT');
xlabel('Frequency (Hz)');
ylabel('|P1(f)|');
saveas(gcf, 'fft_result.png');
"""

        elif script_type == "simulation":
            dt = params.get("dt", 0.01)
            t_end = params.get("t_end", 10)
            return f"""% 系统仿真
dt = {dt};
t_end = {t_end};
t = 0:dt:t_end;

% 系统参数
m = 1;    % 质量
c = 0.5;  % 阻尼
k = 2;    % 弹簧常数

% 状态空间模型
A = [0, 1; -k/m, -c/m];
B = [0; 1/m];
C = [1, 0];
D = 0;

% 初始条件
x0 = [1; 0];

% 仿真
x = zeros(2, length(t));
x(:,1) = x0;
u = ones(size(t));  % 阶跃输入

for i = 1:length(t)-1
    x(:,i+1) = x(:,i) + dt * (A * x(:,i) + B * u(i));
end

% 输出
y = C * x;

% 保存结果
sim_result.t = t;
sim_result.y = y;
sim_result.x = x;
save('sim_result.mat', 'sim_result');

% 绘图
figure;
plot(t, y);
title('System Response');
xlabel('Time (s)');
ylabel('Output');
grid on;
saveas(gcf, 'simulation.png');
"""

        elif script_type == "matrix_ops":
            size = params.get("size", 100)
            return f"""% 矩阵运算示例
n = {size};

% 生成随机矩阵
A = rand(n);
B = rand(n);

% 矩阵乘法
tic;
C = A * B;
t_matmul = toc;

% SVD分解
tic;
[U, S, V] = svd(A);
t_svd = toc;

% 特征值分解
tic;
[eigvecs, eigvals] = eig(A);
t_eig = toc;

% 保存结果
result.C = C;
result.S = diag(S);
result.eigvals = diag(eigvals);
result.times = [t_matmul, t_svd, t_eig];
save('matrix_result.mat', 'result');

fprintf('Matrix multiplication: %.4f seconds\\n', t_matmul);
fprintf('SVD: %.4f seconds\\n', t_svd);
fprintf('Eigenvalue decomposition: %.4f seconds\\n', t_eig);
"""

        elif script_type == "plot_custom":
            x_data = params.get("x", [1, 2, 3, 4, 5])
            y_data = params.get("y", [1, 4, 9, 16, 25])
            title = params.get("title", "Custom Plot")
            return f"""% 自定义绑图
x = {x_data};
y = {y_data};

figure;
plot(x, y, '-o', 'LineWidth', 2, 'MarkerSize', 8);
title('{title}');
xlabel('X');
ylabel('Y');
grid on;
saveas(gcf, 'custom_plot.png');
"""

        else:
            return "% Unknown script type"

    def create_data_exchange_example(self) -> str:
        """
        创建数据交换示例脚本

        Returns:
            MATLAB脚本内容
        """
        return """% Python-MATLAB 数据交换示例
% 读取Python保存的JSON数据
data = jsondecode(fileread('input_data.json'));

% 处理数据
result.x = data.x .^ 2;  % 平方运算
result.y = sin(data.x);   % 正弦运算
result.z = data.x + data.y;

% 保存结果为JSON
jsonStr = jsonencode(result);
fid = fopen('output_data.json', 'w');
fprintf(fid, '%s', jsonStr);
fclose(fid);

fprintf('Data exchange completed!\\n');
"""

    def generate_octave_script(self, script_type: str, params: Dict = None) -> str:
        """
        生成GNU Octave脚本（MATLAB的开源替代）

        Args:
            script_type: 脚本类型
            params: 参数字典

        Returns:
            生成的脚本内容
        """
        # Octave语法与MATLAB基本兼容
        return self.generate_matlab_script(script_type, params)

    def run_with_octave(self, script_content: str, script_name: str = "temp_script.m") -> Dict:
        """
        使用GNU Octave运行脚本

        Args:
            script_content: 脚本内容
            script_name: 脚本名

        Returns:
            运行结果
        """
        script_path = os.path.join(self.data_dir, script_name)
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(script_content)

        try:
            cmd = f"octave --no-gui {script_path}"
            result = subprocess.run(
                cmd, shell=True, capture_output=True, text=True, timeout=60
            )
            return {
                "success": result.returncode == 0,
                "method": "octave",
                "output": result.stdout,
                "error": result.stderr
            }
        except FileNotFoundError:
            return {"success": False, "error": "Octave not installed"}
        except Exception as e:
            return {"success": False, "error": str(e)}
