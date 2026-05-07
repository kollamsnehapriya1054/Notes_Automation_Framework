# Simulates AI-powered locator improvement suggestions

class LocatorSuggester:

    @staticmethod
    def suggest(locator):

        locator_string = str(locator)

        # Suggest stable locator strategy
        if "xpath" in locator_string.lower():

            return (
                "Consider using ID or CSS selector "
                "for better stability"
            )

        elif "id" in locator_string.lower():

            return (
                "ID locator looks stable"
            )

        else:

            return (
                "Consider improving locator strategy"
            )