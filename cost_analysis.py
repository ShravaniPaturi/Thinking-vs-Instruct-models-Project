import statistics


class CostAnalysis:
    """
    Computes token usage and API cost statistics.
    """

    # ==========================================================
    # Prompt Tokens
    # ==========================================================

    def average_prompt_tokens(
        self,
        prompt_tokens
    ):

        return self.average(prompt_tokens)

    # ==========================================================
    # Completion Tokens
    # ==========================================================

    def average_completion_tokens(
        self,
        completion_tokens
    ):

        return self.average(completion_tokens)

    # ==========================================================
    # Reasoning Tokens
    # ==========================================================

    def average_reasoning_tokens(
        self,
        reasoning_tokens
    ):

        return self.average(reasoning_tokens)

    # ==========================================================
    # Total Tokens
    # ==========================================================

    def average_total_tokens(
        self,
        total_tokens
    ):

        return self.average(total_tokens)

    # ==========================================================
    # Average API Cost
    # ==========================================================

    def average_cost(
        self,
        costs
    ):

        return self.average(costs)

    # ==========================================================
    # Total Cost
    # ==========================================================

    def total_cost(
        self,
        costs
    ):

        values = self.clean(costs)

        return round(

            sum(values),

            8

        )

    # ==========================================================
    # Minimum Cost
    # ==========================================================

    def minimum_cost(
        self,
        costs
    ):

        values = self.clean(costs)

        if not values:

            return 0

        return round(

            min(values),

            8

        )

    # ==========================================================
    # Maximum Cost
    # ==========================================================

    def maximum_cost(
        self,
        costs
    ):

        values = self.clean(costs)

        if not values:

            return 0

        return round(

            max(values),

            8

        )

    # ==========================================================
    # Median Cost
    # ==========================================================

    def median_cost(
        self,
        costs
    ):

        values = self.clean(costs)

        if not values:

            return 0

        return round(

            statistics.median(values),

            8

        )

    # ==========================================================
    # Generic Average
    # ==========================================================

    def average(
        self,
        values
    ):

        values = self.clean(values)

        if not values:

            return 0

        return round(

            sum(values) / len(values),

            8

        )

    # ==========================================================
    # Helper
    # ==========================================================

    def clean(
        self,
        values
    ):

        cleaned = []

        for value in values:

            if value is None:

                continue

            try:

                cleaned.append(

                    float(value)

                )

            except Exception:

                continue

        return cleaned