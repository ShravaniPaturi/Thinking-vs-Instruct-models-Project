"""
Model pricing (USD per 1 million tokens)

Reference:
https://platform.openai.com/docs/pricing

Prices can be updated here whenever providers change
their API pricing.
"""

MODEL_PRICING = {

    # ==========================================================
    # OpenAI
    # ==========================================================

    "gpt-4.1": {

        "input": 2.00,

        "output": 8.00

    },

    "gpt-4o-mini": {

        "input": 0.15,

        "output": 0.60

    },

    "o3-mini": {

        "input": 1.10,

        "output": 4.40

    },

    # ==========================================================
    # OpenAI Embeddings
    # ==========================================================

    "text-embedding-3-small": {

        "input": 0.02,

        "output": 0.00

    },

    # ==========================================================
    # DeepSeek
    # ==========================================================

    "deepseek-v4-flash": {

        "input": 0.10,

        "output": 0.25

    },

    # ==========================================================
    # Groq
    # ==========================================================

    "llama-3.1-8b-instant": {

        "input": 0.05,

        "output": 0.08

    }

}