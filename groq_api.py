import time

from openai import OpenAI

from utils.config import GROQ_API_KEY
from utils.cost_calculator import calculate_cost


class GroqClient:
    """
    Client for Groq Models

    Supported Models:
        - llama-3.1-8b-instant
    """

    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def __init__(self):

        self.client = OpenAI(
            api_key=GROQ_API_KEY,
            base_url="https://api.groq.com/openai/v1"
        )

    # ==========================================================
    # Generate Response
    # ==========================================================

    def generate(
        self,
        model_name: str,
        prompt: str
    ):

        last_error = None

        for attempt in range(1, self.MAX_RETRIES + 1):

            try:

                start_time = time.perf_counter()

                response = self.client.chat.completions.create(

                    model=model_name,

                    messages=[
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]

                )

                end_time = time.perf_counter()

                usage = getattr(
                    response,
                    "usage",
                    None
                )

                prompt_tokens = None
                completion_tokens = None
                total_tokens = None
                api_cost = None

                if usage is not None:

                    prompt_tokens = getattr(
                        usage,
                        "prompt_tokens",
                        None
                    )

                    completion_tokens = getattr(
                        usage,
                        "completion_tokens",
                        None
                    )

                    total_tokens = getattr(
                        usage,
                        "total_tokens",
                        None
                    )

                    api_cost = calculate_cost(

                        model_name=model_name,

                        prompt_tokens=prompt_tokens,

                        completion_tokens=completion_tokens

                    )

                return {

                    "provider": "Groq",

                    "model": model_name,

                    "model_type": "instruct",

                    "response": response.choices[0].message.content,

                    "reasoning": None,

                    "response_time": round(
                        end_time - start_time,
                        3
                    ),

                    "prompt_tokens": prompt_tokens,

                    "completion_tokens": completion_tokens,

                    "reasoning_tokens": None,

                    "total_tokens": total_tokens,

                    "api_cost": api_cost,

                    "status": "SUCCESS",

                    "error": None

                }

            except Exception as e:

                last_error = str(e)

                print(
                    f"[Groq Attempt {attempt}/{self.MAX_RETRIES}] {last_error}"
                )

                if attempt < self.MAX_RETRIES:

                    print(
                        f"Retrying in {self.RETRY_DELAY} seconds..."
                    )

                    time.sleep(
                        self.RETRY_DELAY
                    )

        print(
            "Groq failed after maximum retry attempts."
        )

        return {

            "provider": "Groq",

            "model": model_name,

            "model_type": "instruct",

            "response": None,

            "reasoning": None,

            "response_time": None,

            "prompt_tokens": None,

            "completion_tokens": None,

            "reasoning_tokens": None,

            "total_tokens": None,

            "api_cost": None,

            "status": "FAILED",

            "error": last_error

        }