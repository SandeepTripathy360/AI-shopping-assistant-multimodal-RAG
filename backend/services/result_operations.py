class ResultOperations:

    # -----------------------------
    # Highest Rated
    # -----------------------------

    def highest_rating(self, results):

        return sorted(
            results,
            key=lambda x: float(x[0].metadata.get("rating", 0)),
            reverse=True
        )

    # -----------------------------
    # Lowest Price
    # -----------------------------

    def lowest_price(self, results):

        return sorted(
            results,
            key=lambda x: float(x[0].metadata.get("price", 0))
        )

    # -----------------------------
    # Highest Price
    # -----------------------------

    def highest_price(self, results):

        return sorted(
            results,
            key=lambda x: float(x[0].metadata.get("price", 0)),
            reverse=True
        )

    # -----------------------------
    # Compare Products
    # -----------------------------

    def compare(self, results, first, second):

        if first >= len(results) or second >= len(results):
            return None

        return [
            results[first],
            results[second]
        ]