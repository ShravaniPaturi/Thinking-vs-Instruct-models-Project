"""
Prompts used for benchmark evaluation.

Thinking models receive the same prompt.
Instruct models receive the same prompt.

The prompts are intentionally very similar so that the
benchmark remains fair.
"""

PROMPTS = {

    # ==========================================================
    # GSM8K
    # ==========================================================

    "gsm8k": {

        "thinking": """
Solve the following math word problem.

Think carefully through the problem before answering.

Question:
{question}

Provide your final answer clearly.
""",

        "instruct": """
Solve the following math word problem.

Question:
{question}

Provide your final answer clearly.
"""

    },

    # ==========================================================
    # HumanEval
    # ==========================================================

    "humaneval": {

        "thinking": """
Write a correct Python solution for the following programming problem.

Think carefully about the solution before writing the code.

Problem:
{question}

Return only the Python code.
""",

        "instruct": """
Write a correct Python solution for the following programming problem.

Problem:
{question}

Return only the Python code.
"""

    },

    # ==========================================================
    # SQuAD
    # ==========================================================

    "squad": {

        "thinking": """
Answer the question using the provided context.

Think carefully before answering.

Question:
{question}

Provide only the answer.
""",

        "instruct": """
Answer the question using the provided context.

Question:
{question}

Provide only the answer.
"""

    }

}