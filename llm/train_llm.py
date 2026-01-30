import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from tokenizers import Tokenizer

from security_llm import SecurityLLM

# Correct paths
tokenizer = Tokenizer.from_file("sec_tokenizer.json")

with open("llm_training_corpus.txt", "r") as f:
    text = f.read()

tokens = tokenizer.encode(text).ids
print("✅ Total tokens:", len(tokens))

SEQ_LEN = 64


class SOCDataset(Dataset):
    def __init__(self, tokens):
        self.tokens = tokens

    def __len__(self):
        return len(self.tokens) - SEQ_LEN

    def __getitem__(self, idx):
        x = torch.tensor(self.tokens[idx:idx+SEQ_LEN])
        y = torch.tensor(self.tokens[idx+1:idx+SEQ_LEN+1])
        return x, y


dataset = SOCDataset(tokens)
loader = DataLoader(dataset, batch_size=32, shuffle=True)

model = SecurityLLM(vocab_size=tokenizer.get_vocab_size())
optimizer = torch.optim.Adam(model.parameters(), lr=3e-4)  # ✅ better LR
loss_fn = nn.CrossEntropyLoss()

EPOCHS = 1  # enough for this size

for epoch in range(EPOCHS):
    print(f"\n🚀 Starting Epoch {epoch+1}")
    total_loss = 0

    for i, (x, y) in enumerate(loader):
        optimizer.zero_grad()
        out = model(x)
        loss = loss_fn(out.view(-1, out.size(-1)), y.view(-1))
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

        if i % 20 == 0:
            print(f"Epoch {epoch+1} | Batch {i} | Loss {loss.item():.4f}")

    print(f"✅ Epoch {epoch+1} Done | Total Loss: {total_loss:.2f}")

torch.save(model.state_dict(), "security_llm.pth")
print("\n✅ Security LLM trained and saved at security_llm.pth")