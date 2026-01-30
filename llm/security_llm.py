# llm/security_llm.py

import torch
import torch.nn as nn

class SecurityLLM(nn.Module):
    def __init__(self, vocab_size, d_model=256, nhead=8, num_layers=6):
        super().__init__()

        self.embed = nn.Embedding(vocab_size, d_model)

        encoder_layer = nn.TransformerEncoderLayer(
            d_model=d_model,
            nhead=nhead,
            batch_first=True  # ✅ important fix
        )

        self.transformer = nn.TransformerEncoder(
            encoder_layer,
            num_layers=num_layers
        )

        self.fc = nn.Linear(d_model, vocab_size)

    def forward(self, x):
        # x: (batch, seq_len)
        x = self.embed(x)              # (batch, seq_len, d_model)
        x = self.transformer(x)       # (batch, seq_len, d_model)
        return self.fc(x)             # (batch, seq_len, vocab)
