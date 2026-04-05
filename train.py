import torch
from torch.utils.data import Dataset, DataLoader
from transformers import DistilBertTokenizer, DistilBertModel
import torch.nn as nn
import pandas as pd
import numpy as np

# --- 1. Dataset Class ---
class CBTMultiTaskDataset(Dataset):
    def __init__(self, data, tokenizer, max_len=128):
        self.data = data
        self.tokenizer = tokenizer
        self.max_len = max_len
        
        # Mappings
        self.emotion_map = {e: i for i, e in enumerate(["neutral", "sadness", "joy", "fear", "anger"])}
        self.distortion_map = {d: i for i, d in enumerate(["none", "all_or_nothing", "catastrophizing", "mind_reading"])}
        self.intent_map = {i: n for n, i in enumerate(["statement", "question", "crisis"])}
        self.triad_map = {t: i for i, t in enumerate(["neutral", "negative_self", "negative_world", "negative_future"])}

    def __len__(self):
        return len(self.data)

    def __getitem__(self, idx):
        item = self.data.iloc[idx]
        text = str(item['text'])
        
        encoding = self.tokenizer.encode_plus(
            text,
            max_length=self.max_len,
            add_special_tokens=True,
            return_token_type_ids=False,
            padding='max_length',
            truncation=True,
            return_attention_mask=True,
            return_tensors='pt',
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'emotion_label': torch.tensor(self.emotion_map.get(item['emotion'], 0), dtype=torch.long),
            'distortion_label': torch.tensor(self.distortion_map.get(item['distortion'], 0), dtype=torch.long),
            'intent_label': torch.tensor(self.intent_map.get(item['intent'], 0), dtype=torch.long),
            'triad_label': torch.tensor(self.triad_map.get(item['triad_label'], 0), dtype=torch.long)
        }

# --- 2. Model Definition ---
class DistilBERTForCBT(nn.Module):
    def __init__(self, n_emotions, n_distortions, n_intents, n_triad):
        super(DistilBERTForCBT, self).__init__()
        self.bert = DistilBertModel.from_pretrained("distilbert-base-uncased")
        self.drop = nn.Dropout(p=0.3)
        
        # Multi-task heads
        self.emotion_head = nn.Linear(self.bert.config.hidden_size, n_emotions)
        self.distortion_head = nn.Linear(self.bert.config.hidden_size, n_distortions)
        self.intent_head = nn.Linear(self.bert.config.hidden_size, n_intents)
        self.triad_head = nn.Linear(self.bert.config.hidden_size, n_triad)

    def forward(self, input_ids, attention_mask):
        pooled_output = self.bert(
            input_ids=input_ids,
            attention_mask=attention_mask
        )[0][:, 0] # CLS token
        
        output = self.drop(pooled_output)
        
        return {
            "emotion": self.emotion_head(output),
            "distortion": self.distortion_head(output),
            "intent": self.intent_head(output),
            "triad": self.triad_head(output)
        }

# --- 3. Dummy Data Generation & Training Loop ---
if __name__ == "__main__":
    import mlflow
    
    # Generate Dummy Data
    print("Generating dummy data...")
    data = []
    base_texts = [
        ("I feel so sad and useless", "sadness", "labeling", "statement", "negative_self"),
        ("Everyone hates me", "sadness", "mind_reading", "statement", "negative_world"),
        ("I will never be happy", "sadness", "all_or_nothing", "statement", "negative_future"),
        ("I am scared", "fear", "none", "statement", "neutral"),
        ("Today was okay", "neutral", "none", "statement", "neutral")
    ]
    for _ in range(100):
        for t, e, d, i, tr in base_texts:
            data.append({"text": t, "emotion": e, "distortion": d, "intent": i, "triad_label": tr})
    
    df = pd.DataFrame(data)
    
    # Setup
    tokenizer = DistilBertTokenizer.from_pretrained("distilbert-base-uncased")
    dataset = CBTMultiTaskDataset(df, tokenizer)
    loader = DataLoader(dataset, batch_size=4, shuffle=True)
    
    model = DistilBERTForCBT(n_emotions=5, n_distortions=4, n_intents=3, n_triad=4)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model.to(device)
    
    optimizer = torch.optim.AdamW(model.parameters(), lr=2e-5)
    
    # Training
    print("Starting training...")
    mlflow.set_experiment("CBT_DistilBERT_Training")
    
    with mlflow.start_run():
        model.train()
        for epoch in range(1): # 1 epoch for demo
            total_loss = 0
            for batch in loader:
                input_ids = batch['input_ids'].to(device)
                mask = batch['attention_mask'].to(device)
                
                optimizer.zero_grad()
                
                outputs = model(input_ids, mask)
                
                loss_fct = nn.CrossEntropyLoss()
                
                loss = (
                    loss_fct(outputs['emotion'], batch['emotion_label'].to(device)) +
                    loss_fct(outputs['distortion'], batch['distortion_label'].to(device)) + 
                    loss_fct(outputs['intent'], batch['intent_label'].to(device)) +
                    loss_fct(outputs['triad'], batch['triad_label'].to(device))
                )
                
                loss.backward()
                optimizer.step()
                total_loss += loss.item()
            
            print(f"Epoch {epoch} Loss: {total_loss}")
            mlflow.log_metric("loss", total_loss, step=epoch)
            
        # Save
        print("Saving model...")
        torch.save(model.state_dict(), "cbt_distilbert.pth")
        tokenizer.save_pretrained("./tokenizer")
        mlflow.log_artifact("cbt_distilbert.pth")
        print("Training complete.")
