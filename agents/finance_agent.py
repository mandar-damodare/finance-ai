from llm_router import smart_route


class FinanceAgent:

    def __init__(self):
        self.llm = smart_route("deep_analysis")

    def analyze_stock(self, company):

        prompt = f"""
        Analyze {company} as stock investment.

        Return:
        1. Business model
        2. Strengths
        3. Risks
        4. Valuation
        5. Verdict
        """

        r = self.llm.invoke(prompt)

        return getattr(r, "content", str(r))

    def extract_target_price(self, report_text):

        prompt = f"""
        From this report extract:

        - Target price
        - Valuation method
        - Key assumptions
        - Risks

        Report:
        {report_text}
        """

        r = self.llm.invoke(prompt)

        return getattr(r, "content", str(r))