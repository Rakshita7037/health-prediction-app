from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "google/flan-t5-large"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
llm_model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)


def generate_health_summary(prediction: str, glucose: float, haemoglobin: float, cholesterol: float) -> str:
    prompt = f"""
    You are a healthcare assistant.

    Patient Blood Test Results:
    - Glucose: {glucose}
    - Haemoglobin: {haemoglobin}
    - Cholesterol: {cholesterol}

    Predicted Health Risk:
    {prediction}

    Write a professional patient-friendly medical remark.

    Requirements:
    1. Explain the risk in simple language.
    2. Mention possible concerns.
    3. Suggest follow-up or lifestyle recommendations.
    4. Give detailed reasoning based on the blood test results and the predicted risk.
    """

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    outputs = llm_model.generate(
        **inputs,
        max_new_tokens=80,
        num_beams=4,
        early_stopping=True
    )
    print("Generated output tokens:", outputs[0].tolist())
    summary = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )
    print("Generated summary:", summary)
    return summary