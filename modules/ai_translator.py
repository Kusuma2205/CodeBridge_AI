# modules/ai_translator.py
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

# Use a code-specialized small model
MODEL_NAME = "Salesforce/codet5-small"

print("🔄 Loading code translation model... (first time may take ~1 minute)")

# Load model and tokenizer once
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

def translate_code(code: str, source_lang: str, target_lang: str) -> str:
    """
    Translates code from source_lang to target_lang.
    Fully offline and lightweight.
    """
    if not code.strip():
        return "⚠️ Please enter some code."

    # Prepare prompt for codet5
    prompt = f"Translate this {source_lang} code to {target_lang}:\n{code}"

    inputs = tokenizer(prompt, return_tensors="pt")

    # Generate translated code
    outputs = model.generate(
        **inputs,
        max_new_tokens=256,
        do_sample=False  # deterministic output
    )

    result = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return result
