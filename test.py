# check_bert.py
from transformers import BertModel, BertTokenizer
try:
    tokenizer = BertTokenizer.from_pretrained("./pretrained/bert-base-cased")
    model = BertModel.from_pretrained("./pretrained/bert-base-cased")
    print("✅ BERT模型加载成功！")
except Exception as e:
    print(f"❌ 加载失败：{e}")