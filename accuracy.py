
import re
import string


class AccuracyEvaluator:
    """
    Evaluates benchmark accuracy.

    Supported datasets:
    - GSM8K
    - HumanEval
    - SQuAD
    """

    def __init__(self):
        pass

    # ==========================================================
    # Public Evaluation Method
    # ==========================================================

    def evaluate(
        self,
        dataset,
        prediction,
        ground_truth,
        test=None,
        entry_point=None
    ):

        if prediction is None:
            return {
                "accuracy": 0,
                "prediction": None,
                "ground_truth": ground_truth
            }

        dataset = str(dataset).lower()

        if dataset == "gsm8k":
            return self.evaluate_gsm8k(
                prediction,
                ground_truth
            )

        elif dataset == "humaneval":
            return self.evaluate_humaneval(
                prediction=prediction,
                ground_truth=ground_truth,
                test=test,
                entry_point=entry_point
            )

        elif dataset == "squad":
            return self.evaluate_squad(
                prediction,
                ground_truth
            )

        return {
            "accuracy": None,
            "prediction": prediction,
            "ground_truth": ground_truth
        }

    # ==========================================================
    # GSM8K Evaluation
    # ==========================================================

    def evaluate_gsm8k(self, prediction, ground_truth):

        pred = self.extract_numeric_answer(prediction)
        truth = self.extract_numeric_answer(ground_truth)

        score = int(pred == truth) if pred is not None and truth is not None else 0

        return {
            "accuracy": score,
            "prediction": pred,
            "ground_truth": truth
        }

    # ==========================================================
    # HumanEval Evaluation
    # ==========================================================

    def evaluate_humaneval(
        self,
        prediction,
        ground_truth,
        test=None,
        entry_point=None
    ):

        try:

            prediction = str(prediction)
            prediction = prediction.replace("```python", "")
            prediction = prediction.replace("```", "")
            prediction = prediction.strip()

            namespace = {}

            exec(prediction, namespace)

            if entry_point not in namespace:
                return {
                    "accuracy": 0,
                    "prediction": prediction,
                    "ground_truth": ground_truth
                }

            candidate = namespace[entry_point]

            test_namespace = {
                "candidate": candidate
            }

            exec(test, test_namespace)

            test_namespace["check"](candidate)

            return {
                "accuracy": 1,
                "prediction": prediction,
                "ground_truth": ground_truth
            }

        except Exception as e:

            print(f"HumanEval Test Failed: {e}")

            return {
                "accuracy": 0,
                "prediction": prediction,
                "ground_truth": ground_truth
            }

    # ==========================================================
    # SQuAD Evaluation
    # ==========================================================

    def evaluate_squad(self, prediction, ground_truth):

        pred = self.normalize_text(prediction)
        truth = self.normalize_text(ground_truth)

        # Exact match
        if pred == truth:
            accuracy = 1

        # Substring match
        elif truth in pred or pred in truth:
            accuracy = 1

        else:
            ignore_words = {
                "and", "or", "of", "to", "in",
                "on", "for", "with"
            }

            pred_tokens = sorted([
                w for w in pred.split()
                if w not in ignore_words
            ])

            truth_tokens = sorted([
                w for w in truth.split()
                if w not in ignore_words
            ])

            accuracy = int(pred_tokens == truth_tokens)

        return {
            "accuracy": accuracy,
            "prediction": pred,
            "ground_truth": truth
        }

    # ==========================================================
    # Extract Numeric Answer
    # ==========================================================

    def extract_numeric_answer(self, text):

        if text is None:
            return None

        text = str(text).replace(",", "")

        patterns = [
            r"Final\s*Answer\s*[:\-]?\s*\$?(-?\d+\.?\d*)",
            r"Answer\s*[:\-]?\s*\$?(-?\d+\.?\d*)",
            r"####\s*\$?(-?\d+\.?\d*)",
            r"The answer is\s*\$?(-?\d+\.?\d*)",
            r"Therefore.*?\$?(-?\d+\.?\d*)"
        ]

        for pattern in patterns:
            match = re.search(pattern, text, flags=re.IGNORECASE)
            if match:
                return self.convert_number(match.group(1))

        numbers = re.findall(r"-?\d+\.?\d*", text)

        if not numbers:
            return None

        return self.convert_number(numbers[-1])

    # ==========================================================
    # Convert Number
    # ==========================================================

    def convert_number(self, value):

        try:
            value = float(value)
            return int(value) if value.is_integer() else value
        except Exception:
            return None

    # ==========================================================
    # Normalize Text
    # ==========================================================

    def normalize_text(self, text):

        if text is None:
            return ""

        text = str(text).lower()
        text = self.remove_punctuation(text)
        text = self.remove_articles(text)
        text = self.white_space_fix(text)

        return text

    def remove_articles(self, text):
        return re.sub(r"\b(a|an|the)\b", " ", text)

    def remove_punctuation(self, text):
        return "".join(ch for ch in text if ch not in string.punctuation)

    def white_space_fix(self, text):
        return " ".join(text.split())
