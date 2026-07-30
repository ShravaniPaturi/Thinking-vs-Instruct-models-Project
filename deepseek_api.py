import time

from openai import OpenAI

from utils.config import DEEPSEEK_API_KEY
from utils.cost_calculator import calculate_cost


class DeepSeekClient:
    """
    Client for Official DeepSeek API

    Supported Models:
        - deepseek-v4-flash
        - deepseek-v4-pro
    """

    MAX_RETRIES = 3
    RETRY_DELAY = 2
    MAX_TOKENS = 1024
    REQUEST_TIMEOUT = 120

    def __init__(self):

        self.client = OpenAI(

            api_key=DEEPSEEK_API_KEY,

            base_url="https://api.deepseek.com"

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
                    ],

                    reasoning_effort="high",

                    max_tokens=self.MAX_TOKENS,

                    timeout=self.REQUEST_TIMEOUT,

                    extra_body={
                        "thinking": {
                            "type": "enabled"
                        }
                    }

                )

                end_time = time.perf_counter()

                message = response.choices[0].message

                print("=" * 60)
                print("DeepSeek Raw Message")
                print(message)
                print("=" * 60)

                usage = getattr(
                    response,
                    "usage",
                    None
                )

                prompt_tokens = None
                completion_tokens = None
                total_tokens = None
                reasoning_tokens = None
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

                    completion_details = getattr(
                        usage,
                        "completion_tokens_details",
                        None
                    )

                    if completion_details is not None:

                        reasoning_tokens = getattr(
                            completion_details,
                            "reasoning_tokens",
                            None
                        )

                    api_cost = calculate_cost(

                        model_name=model_name,

                        prompt_tokens=prompt_tokens,

                        completion_tokens=completion_tokens

                    )

                return {

                    "provider": "DeepSeek",

                    "model": model_name,

                    "model_type": "thinking",

                    "response": getattr(
                        message,
                        "content",
                        None
                    ),

                    "reasoning": getattr(
                        message,
                        "reasoning_content",
                        None
                    ),

                    "response_time": round(
                        end_time - start_time,
                        3
                    ),

                    "prompt_tokens": prompt_tokens,

                    "completion_tokens": completion_tokens,

                    "reasoning_tokens": reasoning_tokens,

                    "total_tokens": total_tokens,

                    "api_cost": api_cost,

                    "status": "SUCCESS",

                    "error": None

                }

            except Exception as e:

                last_error = str(e)

                print(
                    f"[DeepSeek Attempt {attempt}/{self.MAX_RETRIES}] {last_error}"
                )

                if (

                    "400" in last_error

                    or "401" in last_error

                    or "403" in last_error

                ):

                    break

                if attempt < self.MAX_RETRIES:

                    print(
                        f"Retrying in {self.RETRY_DELAY} seconds..."
                    )

                    time.sleep(
                        self.RETRY_DELAY
                    )

        print(
            "DeepSeek request failed."
        )

        return {

            "provider": "DeepSeek",

            "model": model_name,

            "model_type": "thinking",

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