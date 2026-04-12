# 手撕transformer全过程记录
## 手撕transformer第一天 2026/4/10
### 1.新建文件夹，创建文件
```
transformer-demo/
├── README.md           # 你的学习笔记+步骤记录
├── requirements.txt    # 依赖清单
├── main.py             # 模块测试入口
├── model/              # 核心模型（模块化，易扩展）
│   ├── __init__.py
│   ├── utils.py        # 工具：位置编码、掩码（Transformer核心基础）
│   ├── attention.py    # 多头注意力（Transformer核心）
│   ├── encoder.py      # 编码器
│   ├── decoder.py      # 解码器
│   └── transformer.py  # 完整Transformer组装
└── train.py            # 训练+最终测试脚本
```

### 2.安装依赖
为了方便采用conda创建隔离的环境，Python 3.8+
- 2.1 创建环境
```
conda create -n transformer python=3.8
```
- 2.2 进入环境
```
conda activate transformer
```
- 2.3 安装依赖   

让AI帮我确定需要的依赖，然后安装,国内需要换成阿里云的源
```
pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com
```

