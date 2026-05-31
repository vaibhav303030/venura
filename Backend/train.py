# train.py

import pandas as pd
import os
from datasets import Dataset, DatasetDict
from transformers import (
    MarianMTModel,
    MarianTokenizer,
    Seq2SeqTrainer,
    Seq2SeqTrainingArguments,
    DataCollatorForSeq2Seq
)

FOLDER = os.path.dirname(os.path.abspath(__file__))

CSV_FILE  = os.path.join(FOLDER, "iitb_data.csv")
MODEL_OUT = os.path.join(FOLDER, "my_hindi_model")

# Step 1 - Load CSV
print("Loading dataset...")
df = pd.read_csv(CSV_FILE)
df = df.dropna()
df = df[df["english"].str.strip() != ""]
df = df[df["hindi"].str.strip() != ""]
print(f"Loaded {len(df)} sentence pairs")

# Step 2 - Split into train and test (changed to 4500 and 500)
train_df = df[:18000]
test_df  = df[18000:]

train_dataset = Dataset.from_pandas(train_df)
test_dataset  = Dataset.from_pandas(test_df)

dataset = DatasetDict({
    "train": train_dataset,
    "test":  test_dataset
})

# Step 3 - Load base model
print("Loading Helsinki-NLP base model...")
MODEL_NAME = "Helsinki-NLP/opus-mt-en-hi"
tokenizer  = MarianTokenizer.from_pretrained(MODEL_NAME)
model      = MarianMTModel.from_pretrained(MODEL_NAME)
print("Base model loaded!")

# Step 4 - Tokenize dataset
def preprocess(examples):
    inputs = tokenizer(
        examples["english"],
        max_length=128,
        truncation=True,
        padding="max_length"
    )
    targets = tokenizer(
        examples["hindi"],
        max_length=128,
        truncation=True,
        padding="max_length"
    )
    inputs["labels"] = targets["input_ids"]
    return inputs

print("Tokenizing dataset...")
tokenized_dataset = dataset.map(
    preprocess,
    batched=True,
    remove_columns=["english", "hindi"]
)
print("Tokenizing done!")

# Step 5 - Training settings (faster settings)
training_args = Seq2SeqTrainingArguments(
    output_dir=MODEL_OUT,
    num_train_epochs=3,             # increased to 3
    per_device_train_batch_size=8,
    per_device_eval_batch_size=8,
    warmup_steps=200,
    weight_decay=0.01,
    logging_steps=50,
    eval_strategy="epoch",
    save_strategy="epoch",
    predict_with_generate=True,
    fp16=False,
    load_best_model_at_end=True
)

# Step 6 - Create trainer
data_collator = DataCollatorForSeq2Seq(tokenizer, model=model)

trainer = Seq2SeqTrainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset["train"],
    eval_dataset=tokenized_dataset["test"],
    processing_class=tokenizer,
    data_collator=data_collator
)

# Step 7 - Start training
print("Starting training...")
print("This will take 15 to 30 minutes. Please wait...")
trainer.train()

# Step 8 - Save model
print("Saving your trained model...")
model.save_pretrained(MODEL_OUT)
tokenizer.save_pretrained(MODEL_OUT)
print(f"Model saved in {MODEL_OUT}")
print("Training complete!")