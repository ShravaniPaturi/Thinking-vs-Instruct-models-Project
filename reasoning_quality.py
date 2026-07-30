import json

from api.openai_api import OpenAIClient


class ReasoningQualityEvaluator:
    """
    Evaluates reasoning quality for Thinking Models.

    Intended Models:
        • o3-mini
        • DeepSeek V4 Flash

    Evaluation Model:
        • GPT-4.1
    """

    def __init__(self):

        self.client = OpenAIClient()

    # ==========================================================
    # Evaluate Reasoning
    # ==========================================================

    def evaluate(
        self,
        question,
        reasoning,
        final_answer
    ):

        # ------------------------------------------------------
        # No reasoning available
        # ------------------------------------------------------

        if reasoning is None:

            return self.default_response()

        reasoning = str(reasoning).strip()

        if reasoning == "" or reasoning.lower() == "nan":

            return self.default_response()

        prompt = f"""
You are an expert AI evaluator.

Evaluate ONLY the reasoning process.

Question:
{question}

Reasoning:
{reasoning}

Final Answer:
{final_answer}

Evaluate the reasoning using the following criteria.

1. Logical Flow
- Does the reasoning progress logically?

2. Correctness
- Is the reasoning mathematically or logically correct?

3. Clarity
- Is the reasoning easy to understand?

Scoring Guide

5 = Excellent
4 = Good
3 = Acceptable
2 = Poor
1 = Incorrect

Return ONLY valid JSON.

Example:

{{
    "logical_flow": 5,
    "correctness": 5,
    "clarity": 4,
    "feedback": "Logical reasoning with clear explanation."
}}

Do NOT return markdown.

Do NOT return code blocks.

Do NOT return any extra text.
"""

        try:

            result = self.client.generate(

                model_name="gpt-4.1",

                prompt=prompt

            )

            if result["status"] == "FAILED":

                return self.default_response()

            parsed = self.parse(

                result["response"]

            )

            if (

                parsed["logical_flow"] is not None

                and

                parsed["correctness"] is not None

                and

                parsed["clarity"] is not None

            ):

                parsed["overall"] = round(

                    (

                        parsed["logical_flow"]

                        +

                        parsed["correctness"]

                        +

                        parsed["clarity"]

                    ) / 3,

                    2

                )

            else:

                parsed["overall"] = None

            return parsed

        except Exception:

            return self.default_response()

    # ==========================================================
    # Parse JSON
    # ==========================================================

    def parse(
        self,
        response
    ):

        try:

            data = json.loads(response)

            return {

                "logical_flow": int(
                    data.get("logical_flow", 0)
                ),

                "correctness": int(
                    data.get("correctness", 0)
                ),

                "clarity": int(
                    data.get("clarity", 0)
                ),

                "feedback": data.get(
                    "feedback",
                    ""
                )

            }

        except Exception:

            return {

                "logical_flow": None,

                "correctness": None,

                "clarity": None,

                "feedback": response

            }

    # ==========================================================
    # Default Response
    # ==========================================================

    def default_response(self):

        return {

            "logical_flow": None,

            "correctness": None,

            "clarity": None,

            "overall": None,

            "feedback": None

        }