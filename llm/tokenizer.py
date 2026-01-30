# llm/tokenizer.py
from tokenizers import Tokenizer, models, trainers, pre_tokenizers

def train_tokenizer(corpus_files, save_path="llm/sec_tokenizer.json"):
    tokenizer = Tokenizer(models.BPE())
    tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()

    trainer = trainers.BpeTrainer(vocab_size=20000)
    tokenizer.train(corpus_files, trainer)
    tokenizer.save(save_path)