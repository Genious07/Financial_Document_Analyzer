## Importing libraries and files
from crewai_tools import BaseTool
from pypdf import PdfReader

## Creating custom pdf reader tool
class FinancialDocumentTool(BaseTool):
    name: str = "Financial Document Reader"
    description: str = "Reads the text content of a PDF file."

    def _run(self, file_path: str) -> str:
        """Tool to read data from a pdf file from a path

        Args:
            file_path (str): Path of the pdf file.

        Returns:
            str: Full Financial Document file content
        """
        try:
            reader = PdfReader(file_path)
            full_report = ""
            for page in reader.pages:
                full_report += page.extract_text() + "\n"
            return full_report
        except Exception as e:
            return f"Error reading PDF file: {e}"

## Creating Investment Analysis Tool
class InvestmentTool(BaseTool):
    name: str = "Investment Analyzer"
    description: str = "Analyzes financial data to provide investment insights."

    def _run(self, financial_document_data: str) -> str:
        # Process and analyze the financial document data
        # TODO: Implement more sophisticated investment analysis logic here
        if "revenue" in financial_document_data.lower() and "profit" in financial_document_data.lower():
            return "The financial document shows positive revenue and profit trends, suggesting a potentially good investment."
        else:
            return "The financial document does not contain clear revenue and profit data, so investment is not recommended without further analysis."

## Creating Risk Assessment Tool
class RiskTool(BaseTool):
    name: str = "Risk Assessor"
    description: str = "Assesses the risks associated with an investment based on financial data."

    def _run(self, financial_document_data: str) -> str:
        # TODO: Implement more sophisticated risk assessment logic here
        if "debt" in financial_document_data.lower() or "loss" in financial_document_data.lower():
            return "The financial document indicates potential risks due to debt or losses. A thorough risk assessment is required."
        else:
            return "The financial document does not show any immediate red flags, but a comprehensive risk assessment is always recommended."