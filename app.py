import os
from dotenv import load_dotenv
import httpx
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Deceptive Label Decoder")

class ProductRequest(BaseModel):
    product_name: str

class ProductAnalysis(BaseModel):
    marketing_lie: str
    hidden_ingredients_translation: str
    pragmatic_verdict: str

def decode_product(product_name: str) -> ProductAnalysis:
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    
    system_prompt = (
        "You are a ruthless, forensic nutritionist. Analyze the requested food product. "
        "Expose the marketing deception, translate what the industrial ingredients actually do to the body, "
        "and give a final binary verdict: either 'BUY' or 'DROP' with a one-sentence justification."
    )
    
    json_schema = ProductAnalysis.model_json_schema()
    json_schema["additionalProperties"] = False

    payload = {
        "model": "gpt-4o",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Product Name: {product_name}"}
        ],
        "response_format": {
            "type": "json_schema",
            "json_schema": {
                "name": "product_analysis_schema",
                "schema": json_schema,
                "strict": True
            }
        }
    }
    
    with httpx.Client(timeout=15.0) as client:
        response = client.post(url, headers=headers, json=payload)
        
    if response.status_code != 200:
        raise Exception(f"API Failed: {response.text}")
        
    raw_json = response.json()["choices"][0]["message"]["content"]
    return ProductAnalysis.model_validate_json(raw_json)

@app.post("/decode")
async def api_decode_product(payload: ProductRequest):
    try:
        analysis = decode_product(payload.product_name)
        return {"status": "success", "data": analysis}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    print("\n--- Deceptive Label Decoder Live ---")
    query = input("Enter a product name (e.g., Naked Juice Green Machine): ")
    print("\nAnalyzing ingredients and marketing claims...\n")
    
    try:
        analysis = decode_product(query)
        print(f"[THE MARKETING LIE]\n{analysis.marketing_lie}\n")
        print(f"[INGREDIENT TRANSLATION]\n{analysis.hidden_ingredients_translation}\n")
        print(f"[PRAGMATIC VERDICT]\n{analysis.pragmatic_verdict}\n")
    except Exception as e:
        print(f"Error executing analysis: {e}")
