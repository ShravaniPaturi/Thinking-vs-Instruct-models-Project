from utils.pricing import MODEL_PRICING


def calculate_cost(

    model_name,

    prompt_tokens,

    completion_tokens=0

):

    if model_name not in MODEL_PRICING:

        return None

    if prompt_tokens is None:

        return None

    if completion_tokens is None:

        completion_tokens = 0

    pricing = MODEL_PRICING[model_name]

    input_cost = (

        prompt_tokens

        * pricing["input"]

    ) / 1_000_000

    output_cost = (

        completion_tokens

        * pricing["output"]

    ) / 1_000_000

    total_cost = input_cost + output_cost

    return round(

        total_cost,

        8

    )