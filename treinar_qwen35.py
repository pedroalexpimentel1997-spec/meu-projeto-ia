from unsloth import FastVisionModel

MODELO_BASE = "Qwen/Qwen3.5-2B"

def preparar_modelo():
    model, tokenizer = FastVisionModel.from_pretrained(
        MODELO_BASE,
        load_in_4bit=False,
    )
    model = FastVisionModel.get_peft_model(
        model,
        finetune_vision_layers=True,
        finetune_language_layers=True,
        finetune_attention_modules=True,
        finetune_mlp_modules=True,
        r=16,
        lora_alpha=16,
        lora_dropout=0,
        bias="none",
        modules_to_save=["lm_head", "embed_tokens"],
    )
    return model, tokenizer

if __name__ == "__main__":
    model, tokenizer = preparar_modelo()
    print("Modelo carregado na nuvem:", MODELO_BASE)
