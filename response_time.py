import statistics


class ResponseTimeEvaluator:
    """
    Computes response time statistics.
    """

    # ==========================================================
    # Average Response Time
    # ==========================================================

    def average(
        self,
        response_times
    ):

        values = self.clean(response_times)

        if not values:

            return 0

        return round(

            sum(values) / len(values),

            3

        )

    # ==========================================================
    # Fastest Response
    # ==========================================================

    def minimum(
        self,
        response_times
    ):

        values = self.clean(response_times)

        if not values:

            return 0

        return round(

            min(values),

            3

        )

    # ==========================================================
    # Slowest Response
    # ==========================================================

    def maximum(
        self,
        response_times
    ):

        values = self.clean(response_times)

        if not values:

            return 0

        return round(

            max(values),

            3

        )

    # ==========================================================
    # Median Response Time
    # ==========================================================

    def median(
        self,
        response_times
    ):

        values = self.clean(response_times)

        if not values:

            return 0

        return round(

            statistics.median(values),

            3

        )

    # ==========================================================
    # Standard Deviation
    # ==========================================================

    def standard_deviation(
        self,
        response_times
    ):

        values = self.clean(response_times)

        if len(values) < 2:

            return 0

        return round(

            statistics.stdev(values),

            3

        )

    # ==========================================================
    # Helper
    # ==========================================================

    def clean(
        self,
        response_times
    ):

        cleaned = []

        for value in response_times:

            if value is None:

                continue

            try:

                cleaned.append(

                    float(value)

                )

            except Exception:

                continue

        return cleaned