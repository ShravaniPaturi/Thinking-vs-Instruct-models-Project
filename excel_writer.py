from pathlib import Path
from openpyxl import Workbook, load_workbook


class ExcelWriter:

    def __init__(self, dataset_name):

        self.file_path = Path(
            f"results/{dataset_name}_inference.xlsx"
        )

        self.columns = [
            "Dataset",
            "Question_ID",
            "Provider",
            "Model",
            "Model_Type",
            "Question",
            "Ground_Truth",
            "Test",
            "Entry_Point",
            "Response",
            "Reasoning",
            "Response_Time(sec)",
            "Prompt_Tokens",
            "Completion_Tokens",
            "Reasoning_Tokens",
            "Total_Tokens",
            "API_Cost(USD)",
            "Timestamp"
        ]

        self.create_excel()

    def create_excel(self):

        # Create results folder if it doesn't exist
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

        # Don't recreate if file already exists
        if self.file_path.exists():
            return

        workbook = Workbook()

        sheet = workbook.active
        sheet.title = "Raw_Results"

        sheet.append(self.columns)

        workbook.save(self.file_path)

        print("✓ inference_results.xlsx created.")

    def append_result(self, result: dict):
        
        print("Writing row to Excel...")   
        workbook = load_workbook(self.file_path)

        sheet = workbook["Raw_Results"]

        sheet.append([
            result.get("dataset"),
            result.get("question_id"),
            result.get("provider"),
            result.get("model"),
            result.get("model_type"),
            result.get("question"),
            result.get("ground_truth"),
            result.get("test"),
            result.get("entry_point"),
            result.get("response"),
            result.get("reasoning"),
            result.get("response_time"),
            result.get("prompt_tokens"),
            result.get("completion_tokens"),
            result.get("reasoning_tokens"),
            result.get("total_tokens"),
            result.get("api_cost"),
            result.get("timestamp")
        ])

        workbook.save(self.file_path)

    def clear_results(self):

        workbook = Workbook()

        sheet = workbook.active
        sheet.title = "Raw_Results"

        sheet.append(self.columns)

        workbook.save(self.file_path)

        print("✓ Existing results cleared.")