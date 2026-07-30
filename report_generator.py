from pathlib import Path

import pandas as pd


class ReportGenerator:

    def __init__(self):

        self.file_path = Path(
            "results/squad_evaluation.xlsx"
        )

    # ==========================================================
    # Generate Summary
    # ==========================================================

    def generate(self):

        print("=" * 70)
        print("Generating Summary Report...")
        print("=" * 70)

        raw_df = pd.read_excel(
            self.file_path,
            sheet_name="Raw_Evaluation"
        )

        summary_rows = []

        grouped = raw_df.groupby(
            ["Dataset", "Model"]
        )

        for (dataset, model), group in grouped:

            summary_rows.append({

                "Dataset": dataset,

                "Model": model,

                "Questions":

                    len(group),

                "Accuracy (%)":

                    round(
                        group["Accuracy"].mean() * 100,
                        2
                    ),

                "Avg Response Time (sec)":

                    round(
                        group["Response_Time(sec)"].mean(),
                        3
                    ),

                "Min Response Time (sec)":

                    round(
                        group["Response_Time(sec)"].min(),
                        3
                    ),

                "Max Response Time (sec)":

                    round(
                        group["Response_Time(sec)"].max(),
                        3
                    ),

                "Avg Prompt Tokens":

                    round(
                        group["Prompt_Tokens"].mean(),
                        2
                    ),

                "Avg Completion Tokens":

                    round(
                        group["Completion_Tokens"].mean(),
                        2
                    ),

                "Avg Reasoning Tokens":

                    round(
                        group["Reasoning_Tokens"].mean(),
                        2
                    ),

                "Avg Total Tokens":

                    round(
                        group["Total_Tokens"].mean(),
                        2
                    ),

                "Average Cost (USD)":

                    round(
                        group["API_Cost(USD)"].fillna(0).mean(),
                        6
                    ),

                "Total Cost (USD)":

                    round(
                        group["API_Cost(USD)"].fillna(0).sum(),
                        6
                    ),

                "Average Answer Quality":

                    round(
                        group["Answer_Overall"].mean(),
                        2
                    ),

                "Average Reasoning Quality":

                    round(
                        group["Reasoning_Overall"].mean(),
                        2
                    )

            })

        summary_df = pd.DataFrame(
            summary_rows
        )

        with pd.ExcelWriter(

            self.file_path,

            engine="openpyxl",

            mode="a",

            if_sheet_exists="replace"

        ) as writer:

            summary_df.to_excel(

                writer,

                sheet_name="Summary",

                index=False

            )

        print()
        print("=" * 70)
        print("Summary Sheet Created Successfully.")
        print("=" * 70)