# from evaluation.evaluator import Evaluator
# from dataset.processed_loader import ProcessedDatasetLoader

# from api.openai_api import OpenAIClient
# from api.deepseek_api import DeepSeekClient
# from api.groq_api import GroqClient

# from metrics.accuracy import AccuracyEvaluator
# from metrics.response_time import ResponseTimeEvaluator
# from metrics.cost_analysis import CostAnalysis
# from metrics.answer_quality import AnswerQualityEvaluator
# from metrics.reasoning_quality import ReasoningQualityEvaluator


# # ==========================================================
# # Banner
# # ==========================================================

# def banner():

#     print("\n")
#     print("=" * 70)
#     print("        THINKING vs INSTRUCT MODELS PROJECT")
#     print("=" * 70)


# # ==========================================================
# # Complete Benchmark
# # ==========================================================

# def run_complete_benchmark():

#     evaluator = Evaluator()

#     print("\nDatasets")
#     print("-" * 40)
#     print("1. GSM8K")
#     print("2. HumanEval")
#     print("3. SQuAD")
#     print("-" * 40)

#     choice = input("Choose Dataset : ")

#     dataset_map = {

#         "1": "gsm8k",

#         "2": "humaneval",

#         "3": "squad"

#     }

#     if choice not in dataset_map:

#         print("Invalid Dataset")

#         return

#     limit = input(

#         "Number of Questions (Enter for ALL): "

#     ).strip()

#     if limit == "":

#         limit = None

#     else:

#         limit = int(limit)

#     evaluator.run(

#         dataset_name=dataset_map[choice],

#         limit=limit

#     )


# # ==========================================================
# # Dataset Loader Test
# # ==========================================================

# def test_dataset_loader():

#     loader = ProcessedDatasetLoader()

#     sample = loader.load_questions("gsm8k")[0]

#     print("\n")
#     print("=" * 70)
#     print("DATASET LOADER TEST")
#     print("=" * 70)

#     print("Dataset      :", sample["dataset"])

#     print("Question ID  :", sample["question_id"])

#     print("\nQuestion\n")

#     print(sample["question"])

#     print("\nGround Truth\n")

#     print(sample["ground_truth"])

#     print("\nDataset Loaded Successfully")


# # ==========================================================
# # OpenAI API Test
# # ==========================================================

# def test_openai():

#     client = OpenAIClient()

#     print("\n")
#     print("=" * 70)
#     print("OPENAI API TEST")
#     print("=" * 70)

#     prompt = "What is 25 + 17?"

#     print("\nPrompt")

#     print(prompt)

#     result = client.generate(

#         model_name="gpt-4o-mini",

#         prompt=prompt

#     )

#     print("\nProvider :", result["provider"])

#     print("Model    :", result["model"])

#     print("Status   :", result["status"])

#     print("Time     :", result["response_time"])

#     print("\nResponse\n")

#     print(result["response"])


# # ==========================================================
# # DeepSeek API Test
# # ==========================================================

# def test_deepseek():

#     client = DeepSeekClient()

#     print("\n")
#     print("=" * 70)
#     print("DEEPSEEK API TEST")
#     print("=" * 70)

#     prompt = "What is 25 + 17?"

#     print("\nPrompt")

#     print(prompt)

#     result = client.generate(

#         model_name="deepseek-v4-flash",

#         prompt=prompt

#     )

#     print("\nProvider :", result["provider"])

#     print("Model    :", result["model"])

#     print("Status   :", result["status"])

#     print("Time     :", result["response_time"])

#     print("\nResponse\n")

#     print(result["response"])

#     print("\nReasoning\n")

#     print(result["reasoning"])


# # ==========================================================
# # Groq API Test
# # ==========================================================

# def test_groq():

#     client = GroqClient()

#     print("\n")
#     print("=" * 70)
#     print("GROQ API TEST")
#     print("=" * 70)

#     prompt = "What is 25 + 17?"

#     print("\nPrompt")

#     print(prompt)

#     result = client.generate(

#         model_name="llama-3.1-8b-instant",

#         prompt=prompt

#     )

#     print("\nProvider :", result["provider"])

#     print("Model    :", result["model"])

#     print("Status   :", result["status"])

#     print("Time     :", result["response_time"])

#     print("\nResponse\n")

#     print(result["response"])



# # ==========================================================
# # Accuracy Test
# # ==========================================================

# def test_accuracy():

#     loader = ProcessedDatasetLoader()

#     sample = loader.load_questions("gsm8k")[0]

#     evaluator = AccuracyEvaluator()

#     print("\n")
#     print("=" * 70)
#     print("ACCURACY MODULE TEST")
#     print("=" * 70)

#     print("\nQuestion\n")
#     print(sample["question"])

#     print("\nGround Truth\n")
#     print(sample["ground_truth"])

#     prediction = input(
#         "\nEnter Model Prediction : "
#     )

#     score = evaluator.evaluate(

#         dataset="gsm8k",

#         prediction=prediction,

#         ground_truth=sample["ground_truth"]

#     )

#     print("\nAccuracy Score :", score)

#     if score == 1:

#         print("Prediction is Correct")

#     else:

#         print("Prediction is Incorrect")


# # ==========================================================
# # Response Time Test
# # ==========================================================

# def test_response_time():

#     evaluator = ResponseTimeEvaluator()

#     print("\n")
#     print("=" * 70)
#     print("RESPONSE TIME MODULE TEST")
#     print("=" * 70)

#     response_times = [

#         1.23,

#         2.01,

#         1.75,

#         2.64,

#         1.48

#     ]

#     print("\nSample Response Times")

#     print(response_times)

#     print("\nAverage :", evaluator.average(response_times))

#     print("Minimum :", evaluator.minimum(response_times))

#     print("Maximum :", evaluator.maximum(response_times))

#     print("Median  :", evaluator.median(response_times))


# # ==========================================================
# # Cost Analysis Test
# # ==========================================================

# def test_cost_analysis():

#     evaluator = CostAnalysis()

#     prompt_tokens = [

#         250,

#         280,

#         300,

#         260

#     ]

#     completion_tokens = [

#         70,

#         85,

#         60,

#         90

#     ]

#     reasoning_tokens = [

#         0,

#         120,

#         140,

#         0

#     ]

#     total_tokens = [

#         320,

#         485,

#         500,

#         350

#     ]

#     costs = [

#         0.0015,

#         0.0021,

#         0.0023,

#         0.0018

#     ]

#     print("\n")
#     print("=" * 70)
#     print("COST ANALYSIS MODULE TEST")
#     print("=" * 70)

#     print("\nAverage Prompt Tokens      :", evaluator.average_prompt_tokens(prompt_tokens))

#     print("Average Completion Tokens :", evaluator.average_completion_tokens(completion_tokens))

#     print("Average Reasoning Tokens  :", evaluator.average_reasoning_tokens(reasoning_tokens))

#     print("Average Total Tokens      :", evaluator.average_total_tokens(total_tokens))

#     print("Average API Cost          :", evaluator.average_cost(costs))

#     print("Total API Cost            :", evaluator.total_cost(costs))


# # ==========================================================
# # Answer Quality Test
# # ==========================================================

# def test_answer_quality():

#     loader = ProcessedDatasetLoader()

#     sample = loader.load_questions("gsm8k")[0]

#     evaluator = AnswerQualityEvaluator()

#     print("\n")
#     print("=" * 70)
#     print("ANSWER QUALITY MODULE TEST")
#     print("=" * 70)

#     print("\nQuestion\n")

#     print(sample["question"])

#     print("\nGround Truth\n")

#     print(sample["ground_truth"])

#     answer = input(

#         "\nEnter Model Answer : "

#     )

#     result = evaluator.evaluate(

#         question=sample["question"],

#         ground_truth=sample["ground_truth"],

#         model_answer=answer

#     )

#     print("\nEvaluation")

#     print("-" * 70)

#     for key, value in result.items():

#         print(f"{key:20}: {value}")


# # ==========================================================
# # Reasoning Quality Test
# # ==========================================================

# def test_reasoning_quality():

#     loader = ProcessedDatasetLoader()

#     sample = loader.load_questions("gsm8k")[0]

#     evaluator = ReasoningQualityEvaluator()

#     print("\n")
#     print("=" * 70)
#     print("REASONING QUALITY MODULE TEST")
#     print("=" * 70)

#     print("\nQuestion\n")

#     print(sample["question"])

#     reasoning = input(

#         "\nEnter Reasoning : "

#     )

#     answer = input(

#         "\nEnter Final Answer : "

#     )

#     result = evaluator.evaluate(

#         question=sample["question"],

#         reasoning=reasoning,

#         final_answer=answer

#     )

#     print("\nEvaluation")

#     print("-" * 70)

#     for key, value in result.items():

#         print(f"{key:20}: {value}")


# # ==========================================================
# # Menu
# # ==========================================================

# def menu():

#     print("\n")
#     print("=" * 70)
#     print("THINKING vs INSTRUCT MODELS PROJECT")
#     print("=" * 70)

#     print("\n               BENCHMARK\n")

#     print("1. Run Complete Benchmark")

#     print("\n               METRICS\n")

#     print("2. Test Accuracy Module")
#     print("3. Test Response Time Module")
#     print("4. Test Cost Analysis Module")
#     print("5. Test Answer Quality Module")
#     print("6. Test Reasoning Quality Module")

#     print("\n               DATASET\n")

#     print("7. Test Processed Dataset Loader")

#     print("\n               API TESTING\n")

#     print("8. Test OpenAI API")
#     print("9. Test DeepSeek API")
#     print("10. Test Groq API")

#     print("\n0. Exit")

#     print("=" * 70)


# # ==========================================================
# # Main
# # ==========================================================

# def main():

#     banner()

#     while True:

#         menu()

#         choice = input("\nEnter Choice : ")

#         if choice == "1":

#             run_complete_benchmark()

#         elif choice == "2":

#             test_accuracy()

#         elif choice == "3":

#             test_response_time()

#         elif choice == "4":

#             test_cost_analysis()

#         elif choice == "5":

#             test_answer_quality()

#         elif choice == "6":

#             test_reasoning_quality()

#         elif choice == "7":

#             test_dataset_loader()

#         elif choice == "8":

#             test_openai()

#         elif choice == "9":

#             test_deepseek()

#         elif choice == "10":

#             test_groq()

#         elif choice == "0":

#             print("\nThank You.")
#             break

#         else:

#             print("\nInvalid Choice")


# # ==========================================================
# # Entry Point
# # ==========================================================

# if __name__ == "__main__":

#     main()

from metrics.accuracy import AccuracyEvaluator

accuracy = AccuracyEvaluator()

prediction = "Denmark, Iceland, Norway"
ground_truth = "Denmark, Iceland and Norway"

result = accuracy.evaluate_squad(
    prediction,
    ground_truth
)

print(result)