import torch
import torch.nn as nn
import numpy as np
'''
这是 Transformer 模型的两个核心基础组件：
    1.绝对位置编码：给单词添加「位置信息」（Transformer 本身没有时序感知能力）
    2.掩码工具：屏蔽无效的填充字符、屏蔽解码器未来的字符（防止作弊）
'''
# ===================== 1. 位置编码（绝对位置编码，论文原版）=====================
class PositionalEncoding(nn.Module):
    # 位置编码：给每个词添加位置信息，这里的参数意思是：d_model=模型维度，max_len=最大序列长度，dropout=位置编码后的dropout概率
    def __init__(self, d_model: int, max_len: int = 5000, dropout: float = 0.1):
        super().__init__()
        self.dropout = nn.Dropout(p=dropout)
        
        # 计算位置编码公式：PE(pos,2i)=sin(pos/10000^(2i/d_model)), PE(pos,2i+1)=cos(...)
        position = torch.arange(max_len).unsqueeze(1)
        div_term = torch.exp(torch.arange(0, d_model, 2) * (-np.log(10000.0) / d_model))
        
        pe = torch.zeros(max_len, 1, d_model)
        pe[:, 0, 0::2] = torch.sin(position * div_term)
        pe[:, 0, 1::2] = torch.cos(position * div_term)
        
        # 注册为缓冲区（不参与训练，固定值）
        self.register_buffer('pe', pe)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        x: [序列长度, 批次大小, 模型维度]
        """
        x = x + self.pe[:x.size(0)]
        return self.dropout(x)

# ===================== 2. 掩码工具 =====================
def create_padding_mask(seq: torch.Tensor, pad_token: int = 0) -> torch.Tensor:
    """padding掩码：屏蔽填充的0位置"""
    return (seq == pad_token).unsqueeze(1).unsqueeze(2)  # [batch_size, 1, 1, seq_len]

def create_look_ahead_mask(seq_len: int) -> torch.Tensor:
    """前瞻掩码：解码器屏蔽未来的词（下三角矩阵）"""
    mask = torch.triu(torch.ones(seq_len, seq_len), diagonal=1)
    return mask == 0  # 下三角为True，上三角为False
if __name__ == '__main__':
    # 超参数（用小尺寸，方便看结果）
    d_model = 12    # 模型维度
    seq_len = 5     # 序列长度
    batch_size = 2  # 批次大小

    print("="*50)
    print("1. 测试 位置编码")
    pe = PositionalEncoding(d_model=d_model)
    # 构造输入：模拟词嵌入 [seq_len, batch_size, d_model]
    x = torch.randn(seq_len, batch_size, d_model)
    print(f"输入词嵌入形状: {x.shape}")
    # 前向传播
    output = pe(x)
    print(f"输出形状(和输入一致): {output.shape}")
    print("位置编码：给每个词添加了位置信息，形状不变！")

    print("\n" + "="*50)
    print("2. 测试 填充掩码（屏蔽填充0）")
    # 构造输入：2个句子，长度5，用0填充 [batch_size, seq_len]
    seq = torch.tensor([[1, 2, 3, 0, 0], [4, 5, 0, 0, 0]])
    print(f"原始序列:\n{seq}")
    mask = create_padding_mask(seq)
    print(f"填充掩码形状: {mask.shape}")
    print(f"填充掩码（True=屏蔽填充0）:\n{mask.squeeze()}")

    print("\n" + "="*50)
    print("3. 测试 前瞻掩码（解码器屏蔽未来词）")
    mask = create_look_ahead_mask(seq_len=5)
    print(f"前瞻掩码形状: {mask.shape}")
    print("前瞻掩码（True=可见，False=屏蔽未来词）:")
    print(mask.int())  # 转成数字更直观