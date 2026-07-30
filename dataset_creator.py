import json
from pathlib import Path

from datasets import load_from_disk


class DatasetCreator:
    """
    Creates fixed evaluation datasets.

    Run only once.
    """

    def __init__(self):

        self.output_dir = Path("data/processed")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    # ==========================================================
    # Public
    # ==========================================================

    def create_all(self):

        self.create_gsm8k()
        self.create_humaneval()
        self.create_squad()

        print("\nAll processed datasets created successfully.")

    # ==========================================================
    # GSM8K
    # ==========================================================

    def create_gsm8k(self):

        dataset = load_from_disk("data/gsm8k")["test"]

        data = []

        for idx, row in enumerate(dataset.select(range(200))):

            data.append({

                "question_id": idx + 1,

                "question": row["question"],

                "ground_truth": row["answer"]

            })

        self.save_json(
            "gsm8k_200.json",
            data
        )

        print("✓ gsm8k_200.json")

    # ==========================================================
    # HumanEval
    # ==========================================================

    def create_humaneval(self):

        dataset = load_from_disk("data/humaneval")["test"]

        data = []

        for idx, row in enumerate(dataset.select(range(50))):

            data.append({

                "question_id": idx + 1,

                "prompt": row["prompt"],

                "canonical_solution": row["canonical_solution"],

                "test": row["test"],

                "entry_point": row["entry_point"]

            })

        self.save_json(
            "humaneval_50.json",
            data
        )

        print("✓ humaneval_50.json")

    # ==========================================================
    # SQuAD
    # ==========================================================

    def create_squad(self):

        dataset = load_from_disk("data/squad")["validation"]

        data = []

        question_id = 1

        for row in dataset:

            if len(row["answers"]["text"]) == 0:
                continue

            data.append({

                "question_id": question_id,

                "context": row["context"],

                "question": row["question"],

                "ground_truth": row["answers"]["text"][0]

            })

            question_id += 1

            if len(data) == 50:
                break

        self.save_json(
            "squad_50.json",
            data
        )

        print("✓ squad_50.json")

    # ==========================================================
    # Save
    # ==========================================================

    def save_json(
        self,
        filename,
        data
    ):

        path = self.output_dir / filename

        with open(
            path,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4,
                ensure_ascii=False
            )