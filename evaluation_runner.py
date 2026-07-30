from pathlib import Path

import pandas as pd

from metrics.accuracy import AccuracyEvaluator
from metrics.similarity import SimilarityEvaluator
from metrics.answer_quality import AnswerQualityEvaluator
from metrics.reasoning_quality import ReasoningQualityEvaluator
from metrics.response_time import ResponseTimeEvaluator
from metrics.cost_analysis import CostAnalysis


class EvaluationRunner:
    """
    Runs complete benchmark evaluation.

    Generates:

        results/evaluation_results.xlsx

    Sheets

        • Raw_Evaluation
        • Summary
    """

    # ==========================================================
    # Constructor
    # ==========================================================



    def __init__(self, dataset_name):

        self.input_file = Path(
            f"results/{dataset_name}_inference.xlsx"
        )

        self.output_file = Path(
            f"results/{dataset_name}_evaluation.xlsx"
        )

        self.accuracy = AccuracyEvaluator()

        self.similarity = SimilarityEvaluator()

        self.answer_quality = AnswerQualityEvaluator()

        self.reasoning_quality = ReasoningQualityEvaluator()

        self.response_time = ResponseTimeEvaluator()

        self.cost = CostAnalysis()

    # ==========================================================
    # Run Evaluation
    # ==========================================================

    def run(self):

        print("\n" + "=" * 70)
        print("LOADING INFERENCE RESULTS")
        print("=" * 70)

        inference_df = pd.read_excel(

            self.input_file,

            sheet_name="Raw_Results"

        )

        print(

            f"Loaded {len(inference_df)} inference records."

        )

        # ------------------------------------------------------
        # Similarity Evaluation
        # ------------------------------------------------------

        print("\nRunning Similarity Evaluation...\n")

        similarity_df = self.similarity.run(

            inference_df

        )

        print(similarity_df)

        print(inference_df[["Question_ID","Model"]])

                # ======================================================
        # Similarity Lookup Dictionary
        # ======================================================

        similarity_lookup = {}

        for _, sim_row in similarity_df.iterrows():

            similarity_lookup[

                (

                    int(sim_row["Question_ID"]),

                    sim_row["Model_1"].strip()

                )

            ] = sim_row

            similarity_lookup[

                (

                    int(sim_row["Question_ID"]),

                    sim_row["Model_2"].strip()

                )

            ] = sim_row

        rows = []

        total = len(inference_df)

        print("\n" + "=" * 70)
        print("RUNNING MODEL EVALUATIONS")
        print("=" * 70)

                # ======================================================
        # Evaluate Every Model Response
        # ======================================================

        for index, row in inference_df.iterrows():

            print(

                f"Evaluating {index + 1}/{total} "

                f"({row['Model']})"

            )

            # --------------------------------------------------
            # Accuracy
            # --------------------------------------------------

            accuracy = self.accuracy.evaluate(

                dataset=row["Dataset"],

                prediction=row["Response"],

                ground_truth=row["Ground_Truth"],

                test=row["Test"],
                
                entry_point=row["Entry_Point"]

            )

            print("Dataset:", row["Dataset"])
            print("Accuracy:", accuracy)

            # --------------------------------------------------
            # Answer Quality
            # --------------------------------------------------

            answer = self.answer_quality.evaluate(

                question=row["Question"],

                ground_truth=row["Ground_Truth"],

                model_answer=row["Response"]

            )

            # --------------------------------------------------
            # Reasoning Quality
            # --------------------------------------------------

            reasoning_input = row["Reasoning"]

            # --------------------------------------------------
            # Fallback for Thinking Models
            # --------------------------------------------------

            if (
                row["Model_Type"] == "thinking"
                and
                (
                    reasoning_input is None
                    or
                    str(reasoning_input).strip() == ""
                    or
                    str(reasoning_input).lower() == "nan"
                )
            ):

                reasoning_input = row["Response"]

            reasoning = self.reasoning_quality.evaluate(

                question=row["Question"],

                reasoning=reasoning_input,

                final_answer=row["Response"]

            )

            # --------------------------------------------------
            # Similarity
            # --------------------------------------------------

            similarity_score = None

            pair_type = None

            embedding_cost = None

            key = (

                int(row["Question_ID"]),

                row["Model"].strip()

            )

            sim = similarity_lookup.get(key)

            print("Key:", key)
            print("Similarity:", sim)

            if sim is not None:

                similarity_score = sim["Cosine_Similarity"]

                pair_type = sim["Pair"]

                embedding_cost = sim["Embedding_Cost"]

            rows.append({

                "Dataset": row["Dataset"],

                "Question_ID": row["Question_ID"],

                "Provider": row["Provider"],

                "Model": row["Model"],

                "Model_Type": row["Model_Type"],

                "Similarity_Pair": pair_type,

                "Cosine_Similarity": similarity_score,

                "Embedding_Cost": embedding_cost,

                "Question": row["Question"],

                "Ground_Truth": row["Ground_Truth"],

                "Response": row["Response"],

                "Accuracy": accuracy["accuracy"],

                "Response_Time(sec)": row["Response_Time(sec)"],

                "Prompt_Tokens": row["Prompt_Tokens"],

                "Completion_Tokens": row["Completion_Tokens"],

                "Reasoning_Tokens": row["Reasoning_Tokens"],

                "Total_Tokens": row["Total_Tokens"],

                "API_Cost(USD)": row["API_Cost(USD)"],

                "Answer_Correctness": answer["correctness"],

                "Answer_Clarity": answer["clarity"],

                "Answer_Completeness": answer["completeness"],

                "Answer_Overall": answer["overall"],

                "Answer_Feedback": answer["feedback"],

                "Reasoning_Logical_Flow": reasoning["logical_flow"],

                "Reasoning_Correctness": reasoning["correctness"],

                "Reasoning_Clarity": reasoning["clarity"],

                "Reasoning_Overall": reasoning["overall"],

                "Reasoning_Feedback": reasoning["feedback"]

            })

        raw_df = pd.DataFrame(rows)

                # ======================================================
        # Summary Statistics
        # ======================================================

        print("\nGenerating Summary...")

        summary_rows = []

        models = sorted(

            raw_df["Model"].unique()

        )

        for model in models:

            model_df = raw_df[

                raw_df["Model"] == model

            ]

            summary_rows.append({

                "Model": model,

                "Provider": model_df["Provider"].iloc[0],

                "Model_Type": model_df["Model_Type"].iloc[0],

                # ------------------------------------------
                # Accuracy
                # ------------------------------------------

                "Average_Accuracy":

                    round(

                        model_df["Accuracy"].mean(),

                        4

                    ),

                # ------------------------------------------
                # Similarity
                # ------------------------------------------

                "Average_Cosine_Similarity":

                    round(

                        model_df["Cosine_Similarity"].mean(),

                        4

                    ),

                # ------------------------------------------
                # Answer Quality
                # ------------------------------------------

                "Average_Answer_Quality":

                    round(

                        model_df["Answer_Overall"].mean(),

                        2

                    ),

                # ------------------------------------------
                # Reasoning Quality
                # ------------------------------------------

                "Average_Reasoning_Quality":

                    round(

                        model_df["Reasoning_Overall"].mean(),

                        2

                    ),

                # ------------------------------------------
                # Response Time
                # ------------------------------------------

                "Average_Response_Time(sec)":

                    self.response_time.average(

                        model_df["Response_Time(sec)"]

                    ),

                "Minimum_Response_Time(sec)":

                    self.response_time.minimum(

                        model_df["Response_Time(sec)"]

                    ),

                "Maximum_Response_Time(sec)":

                    self.response_time.maximum(

                        model_df["Response_Time(sec)"]

                    ),

                # ------------------------------------------
                # Tokens
                # ------------------------------------------

                "Average_Prompt_Tokens":

                    self.cost.average_prompt_tokens(

                        model_df["Prompt_Tokens"]

                    ),

                "Average_Completion_Tokens":

                    self.cost.average_completion_tokens(

                        model_df["Completion_Tokens"]

                    ),

                "Average_Total_Tokens":

                    self.cost.average_total_tokens(

                        model_df["Total_Tokens"]

                    ),

                # ------------------------------------------
                # Cost
                # ------------------------------------------

                "Average_API_Cost(USD)":

                    self.cost.average_cost(

                        model_df["API_Cost(USD)"]

                    ),

                "Total_API_Cost(USD)":

                    self.cost.total_cost(

                        model_df["API_Cost(USD)"]

                    )

            })

        summary_df = pd.DataFrame(

            summary_rows

        )

                # ======================================================
        # Save Evaluation Results
        # ======================================================

        print("\nSaving Evaluation Results...")

        with pd.ExcelWriter(

            self.output_file,

            engine="openpyxl"

        ) as writer:

            raw_df.to_excel(

                writer,

                sheet_name="Raw_Evaluation",

                index=False

            )

            summary_df.to_excel(

                writer,

                sheet_name="Summary",

                index=False

            )

        print("\n" + "=" * 70)
        print("EVALUATION COMPLETED")
        print("=" * 70)

        print(

            f"Evaluation File : {self.output_file}"

        )

        print(

            f"Models Evaluated : {raw_df['Model'].nunique()}"

        )

        print(

            f"Responses Evaluated : {len(raw_df)}"

        )

        print(

            f"Questions Evaluated : "

            f"{raw_df['Question_ID'].nunique()}"

        )

        print("=" * 70)