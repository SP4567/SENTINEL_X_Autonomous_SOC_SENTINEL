from tokenizers import Tokenizer, models, trainers, pre_tokenizers

tokenizer = Tokenizer(models.BPE())
tokenizer.pre_tokenizer = pre_tokenizers.Whitespace()

trainer = trainers.BpeTrainer(vocab_size=5000, special_tokens=["[PAD]", "[UNK]"])

tokenizer.train(["llm_training_corpus.txt"], trainer)
tokenizer.save("sec_tokenizer.json")

print("✅ Security tokenizer trained.")