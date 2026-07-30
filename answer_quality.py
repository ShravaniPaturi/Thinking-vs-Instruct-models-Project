import json

from api.openai_api import OpenAIClient


class AnswerQualityEvaluator:
    """
    Evaluates answer quality using GPT-4o-mini.

    Metrics:
        - Correctness
        - Clarity
        - Completeness

    Returns a dictionary containing the evaluation scores.
    """

    def __init__(self):

        self.client = OpenAIClient()

    # ==========================================================
    # Evaluate Answer Quality
    # ==========================================================

    def evaluate(
        self,
        question,
        ground_truth,
        model_answer
    ):

        prompt = f"""
You are an expert AI evaluator.

Evaluate ONLY the MODEL ANSWER.

Question:
{question}

Ground Truth:
{ground_truth}

Model Answer:
{model_answer}

Evaluate the answer using the following criteria.

1. Correctness
- Is the answer factually correct?

2. Clarity
- Is the answer easy to understand?

3. Completeness
- Does the answer completely answer the question?

Scoring Guide

5 = Excellent
4 = Good
3 = Acceptable
2 = Poor
1 = Incorrect

Compute:

overall = average(correctness, clarity, completeness)

Return ONLY valid JSON.

Example:

{{
    "correctness": 5,
    "clarity": 4,
    "completeness": 5,
    "overall": 4.67,
    "feedback": "Correct, complete and clearly explained."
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

            return self.parse(

                result["response"]

            )

        except Exception:

            return self.default_response()

    # ==========================================================
    # Parse JSON Response
    # ==========================================================

    def parse(
        self,
        response
    ):

        try:

            data = json.loads(response)

            return {

                "correctness": int(
                    data.get("correctness", 0)
                ),

                "clarity": int(
                    data.get("clarity", 0)
                ),

                "completeness": int(
                    data.get("completeness", 0)
                ),

                "overall": float(
                    data.get("overall", 0)
                ),

                "feedback": data.get(
                    "feedback",
                    ""
                )

            }

        except Exception:

            return {

                "correctness": None,

                "clarity": None,

                "completeness": None,

                "overall": None,

                "feedback": response

            }

    # ==========================================================
    # Default Response
    # ==========================================================

    def default_response(self):

        return {

            "correctness": None,

            "clarity": None,

            "completeness": None,

            "overall": None,

            "feedback": None

        }