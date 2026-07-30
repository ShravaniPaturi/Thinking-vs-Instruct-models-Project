import numpy as np
import pandas as pd

from api.openai_api import OpenAIClient


class SimilarityEvaluator:
    """
    Computes cosine similarity between model responses
    using OpenAI Embeddings.
    """

    def __init__(self):

        self.openai = OpenAIClient()

    # ==========================================================
    # Cosine Similarity
    # ==========================================================

    def cosine_similarity(

        self,

        embedding1,

        embedding2

    ):

        embedding1 = np.array(embedding1)

        embedding2 = np.array(embedding2)

        similarity = np.dot(

            embedding1,

            embedding2

        ) / (

            np.linalg.norm(embedding1)

            *

            np.linalg.norm(embedding2)

        )

        return round(

            float(similarity),

            4

        )
    
        # ==========================================================
    # Compare Two Responses
    # ==========================================================

    def compare_responses(
        self,
        response1,
        response2
    ):

        embedding1 = self.openai.get_embedding(response1)

        embedding2 = self.openai.get_embedding(response2)

        if embedding1["status"] == "FAILED":
            print("\nEmbedding 1 FAILED")
            print(embedding1["error"])

        if embedding2["status"] == "FAILED":
            print("\nEmbedding 2 FAILED")
            print(embedding2["error"])

        if (
            embedding1["status"] == "FAILED"
            or
            embedding2["status"] == "FAILED"
        ):
            return {
                "similarity": None,
                "embedding_cost": None,
                "status": "FAILED"
            }

        similarity = self.cosine_similarity(
            embedding1["embedding"],
            embedding2["embedding"]
        )

        total_cost = round(
            embedding1["api_cost"] +
            embedding2["api_cost"],
            8
        )

        return {
            "similarity": similarity,
            "embedding_cost": total_cost,
            "status": "SUCCESS"
        }
    # ==========================================================
    # Compare One Model Pair
    # ==========================================================

    def compare_pair(
        self,
        model_df,
        pair_name
    ):

        if len(model_df) != 2:

            return None

        model1 = model_df.iloc[0]

        model2 = model_df.iloc[1]

        print(f"\nComparing {model1['Model']} vs {model2['Model']}")

        result = self.compare_responses(
            model1["Response"],
            model2["Response"]
        )

        print(result)

        if result["status"] == "FAILED":
            print("Similarity Failed!")
            return None

        return {

            "Dataset": model1["Dataset"],

            "Question_ID": model1["Question_ID"],

            "Pair": pair_name,

            "Model_1": model1["Model"],

            "Model_2": model2["Model"],

            "Cosine_Similarity": result["similarity"],

            "Embedding_Cost": result["embedding_cost"]

        }
    
        # ==========================================================
    # Evaluate Similarity
    # ==========================================================

    def evaluate(
        self,
        inference_df
    ):

        similarity_results = []

        question_ids = sorted(

            inference_df["Question_ID"].unique()

        )

        print("\n" + "=" * 70)
        print("COSINE SIMILARITY EVALUATION")
        print("=" * 70)

        for question_id in question_ids:

            print(f"\nProcessing Question {question_id}")

            question_df = inference_df[

                inference_df["Question_ID"] == question_id

            ]

            # ==================================================
            # Thinking Models
            # ==================================================

            thinking_df = question_df[

                question_df["Model_Type"] == "thinking"

            ]
            print("\n--------------------------------")
            print("Question:", question_id)
            print("Thinking Models Found:")
            print(thinking_df[["Model"]])
            print("Count:", len(thinking_df))

            if len(thinking_df) == 2:

                print("Comparing Thinking Models...")

                result = self.compare_pair(
                    thinking_df,
                    "Thinking"
                )

                print("Thinking Result:", result)

                if result is not None:
                    similarity_results.append(result)

            # ==================================================
            # Instruct Models
            # ==================================================

            instruct_df = question_df[

                question_df["Model_Type"] == "instruct"

            ]

            print("Instruct Models Found:")
            print(instruct_df[["Model"]])
            print("Count:", len(instruct_df))

            if len(instruct_df) == 2:

                print("Comparing Instruct Models...")

                result = self.compare_pair(
                    instruct_df,
                    "Instruct"
                )

                print("Instruct Result:", result)

                if result is not None:
                    similarity_results.append(result)

        similarity_df = pd.DataFrame(

            similarity_results

        )

        return similarity_df
    
        # ==========================================================
    # Run Similarity Evaluation
    # ==========================================================

    def run(
        self,
        inference_df
    ):

        similarity_df = self.evaluate(

            inference_df

        )

        self.print_summary(

            similarity_df

        )

        return similarity_df

    # ==========================================================
    # Print Summary
    # ==========================================================

    def print_summary(
        self,
        similarity_df
    ):

        print("\n" + "=" * 70)
        print("SIMILARITY SUMMARY")
        print("=" * 70)

        if similarity_df.empty:

            print("No similarity results generated.")

            print("=" * 70)

            return

        # ------------------------------------------------------
        # Thinking Models
        # ------------------------------------------------------

        thinking = similarity_df[

            similarity_df["Pair"] == "Thinking"

        ]

        if not thinking.empty:

            print(

                f"Thinking Average Similarity : "

                f"{thinking['Cosine_Similarity'].mean():.4f}"

            )

            print(

                f"Thinking Average Cost       : "

                f"${thinking['Embedding_Cost'].mean():.8f}"

            )

        # ------------------------------------------------------
        # Instruct Models
        # ------------------------------------------------------

        instruct = similarity_df[

            similarity_df["Pair"] == "Instruct"

        ]

        if not instruct.empty:

            print(

                f"Instruct Average Similarity : "

                f"{instruct['Cosine_Similarity'].mean():.4f}"

            )

            print(

                f"Instruct Average Cost       : "

                f"${instruct['Embedding_Cost'].mean():.8f}"

            )

        print("=" * 70)

        print("\nSimilarity Evaluation Completed.\n")