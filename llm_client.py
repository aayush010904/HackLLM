# llm_client.py

import os
import json
from transformers import AutoTokenizer, AutoModelWithLMHead

# --- FIX for old library version ---
# This uses the older class name compatible with your model
# and prevents the ImportError.

# --- Load Your Local Model at Startup ---
# This ensures the model is loaded into memory only once.
MODEL_PATH = "./fine_tuned_model"
GEN_CONFIG_PATH = os.path.join(MODEL_PATH, "generation_config.json")
print("Loading local summarization model...")
try:
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    model = AutoModelWithLMHead.from_pretrained(MODEL_PATH)
    # Load generation config
    with open(GEN_CONFIG_PATH, "r") as f:
        gen_config = json.load(f)
    print("Local model loaded successfully.")
except Exception as e:
    print(f"Error loading local model: {e}")
    tokenizer = None
    model = None
    gen_config = {}

def generate_summary(text: str) -> str:
    """
    Generates a summary for a given text using the local fine-tuned model.
    """
    if not tokenizer or not model:
        return "Error: Summarization model is not available."

    # Prepare the input for your specific model
    # (e.g., adding the control token if you used one)
    conditional_input = f"<clinician> {text}"
    
    inputs = tokenizer(
        conditional_input, 
        return_tensors="pt", 
        max_length=1024, 
        truncation=True
    )

    # Generate the summary
    summary_ids = model.generate(
        inputs["input_ids"],
        num_beams=gen_config.get("num_beams", 4),
        max_length=gen_config.get("max_length", 150),
        min_length=gen_config.get("min_length", 56),
        early_stopping=gen_config.get("early_stopping", True),
        no_repeat_ngram_size=gen_config.get("no_repeat_ngram_size", 3),
        length_penalty=gen_config.get("length_penalty", 2.0),
        eos_token_id=gen_config.get("eos_token_id", 2),
        pad_token_id=gen_config.get("pad_token_id", 1)
    )

    # Decode and return the summary
    summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
    return summary