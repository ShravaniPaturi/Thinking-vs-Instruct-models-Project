import json
from pathlib import Path


class ProcessedDatasetLoader:
    """
    Loads the processed benchmark datasets.
    """

    def __init__(self):

        # ======================================================
        # Project Root
        #
        # dataset/
        #    processed_loader.py
        #
        # parent      -> dataset
        # parent.parent -> Project2
        # ======================================================

        project_root = Path(__file__).resolve().parent.parent

        self.base_path = (
            project_root
            / "data"
            / "processed"
        )

    # ==========================================================
    # Load Dataset
    # ==========================================================

    def load_questions(self, dataset_name: str):

        file_map = {

            "gsm8k": "gsm8k_200.json",

            "humaneval": "humaneval_50.json",

            "squad": "squad_50.json"

        }

        if dataset_name not in file_map:

            raise ValueError(
                f"Unknown dataset: {dataset_name}"
            )

        file_path = self.base_path / file_map[dataset_name]

        if not file_path.exists():

            raise FileNotFoundError(

                f"\nDataset not found:\n{file_path}"

            )

        with open(

            file_path,

            "r",

            encoding="utf-8"

        ) as file:

            data = json.load(file)

        return self.standardize(

            data,

            dataset_name

        )

    # ==========================================================
    # Standardize Dataset
    # ==========================================================

    def standardize(

        self,

        data,

        dataset_name

    ):

        standardized = []

        for row in data:

            sample = {

                "dataset": dataset_name,

                "question_id": row["question_id"],

                "question": None,

                "context": None,

                "ground_truth": None,

                "test": None,

                "canonical_solution": None,

                "entry_point": None

            }

            # --------------------------------------------------
            # GSM8K
            # --------------------------------------------------

            if dataset_name == "gsm8k":

                sample["question"] = row["question"]

                sample["ground_truth"] = row["ground_truth"]

            # --------------------------------------------------
            # HumanEval
            # --------------------------------------------------

            elif dataset_name == "humaneval":

                sample["question"] = row["prompt"]

                sample["ground_truth"] = row["canonical_solution"]

                sample["test"] = row["test"]

                sample["canonical_solution"] = row["canonical_solution"]

                sample["entry_point"] = row["entry_point"]

            # --------------------------------------------------
            # SQuAD
            # --------------------------------------------------

            elif dataset_name == "squad":

                sample["context"] = row["context"]

                sample["question"] = row["question"]

                sample["ground_truth"] = row["ground_truth"]

            standardized.append(sample)

        return standardized