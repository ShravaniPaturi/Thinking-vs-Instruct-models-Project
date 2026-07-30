import time

from openai import OpenAI

from utils.config import OPENAI_API_KEY
from utils.cost_calculator import calculate_cost


class OpenAIClient:
    """
    Client for OpenAI Models

    Supported Models:
        - gpt-4o-mini
        - o3-mini
    """

    MAX_RETRIES = 3
    RETRY_DELAY = 2

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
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

                message = response.choices[0].message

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

                    # ------------------------------------------------------
                    # Calculate API Cost
                    # ------------------------------------------------------

                    api_cost = calculate_cost(

                        model_name=model_name,

                        prompt_tokens=prompt_tokens,

                        completion_tokens=completion_tokens

                    )

                model_type = (

                    "thinking"

                    if model_name == "o3-mini"

                    else "instruct"

                )

                return {

                    "provider": "OpenAI",

                    "model": model_name,

                    "model_type": model_type,

                    "response": getattr(
                        message,
                        "content",
                        None
                    ),

                    # OpenAI Chat Completions API
                    # does not expose reasoning text

                    "reasoning": None,

                    "response_time": round(
                        end_time - start_time,
                        3
                    ),

                    "prompt_tokens": prompt_tokens,

                    "completion_tokens": completion_tokens,

                    # OpenAI does not expose reasoning tokens

                    "reasoning_tokens": None,

                    "total_tokens": total_tokens,

                    "api_cost": api_cost,

                    "status": "SUCCESS",

                    "error": None

                }

            except Exception as e:

                last_error = str(e)

                print(
                    f"[OpenAI Attempt {attempt}/{self.MAX_RETRIES}] {last_error}"
                )

                if attempt < self.MAX_RETRIES:

                    print(
                        f"Retrying in {self.RETRY_DELAY} seconds..."
                    )

                    time.sleep(
                        self.RETRY_DELAY
                    )

        # ======================================================
        # Failed after all retries
        # ======================================================

        print(
            "OpenAI failed after maximum retry attempts."
        )

        return {

            "provider": "OpenAI",

            "model": model_name,

            "model_type": (

                "thinking"

                if model_name == "o3-mini"

                else "instruct"

            ),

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
    
        # ==========================================================
    # Generate Embedding
    # ==========================================================

    def get_embedding(
        self,
        text: str
    ):

        try:

            response = self.client.embeddings.create(

                model="text-embedding-3-small",

                input=text

            )

            embedding = response.data[0].embedding

            usage = getattr(
                response,
                "usage",
                None
            )

            prompt_tokens = None
            api_cost = None

            if usage is not None:

                prompt_tokens = getattr(

                    usage,

                    "prompt_tokens",

                    None

                )

                api_cost = calculate_cost(

                    model_name="text-embedding-3-small",

                    prompt_tokens=prompt_tokens,

                    completion_tokens=0

                )

            return {

                "embedding": embedding,

                "prompt_tokens": prompt_tokens,

                "api_cost": api_cost,

                "status": "SUCCESS"

            }

        except Exception as e:

            return {

                "embedding": None,

                "prompt_tokens": None,

                "api_cost": None,

                "status": "FAILED",

                "error": str(e)

            }