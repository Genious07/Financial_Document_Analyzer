## Importing libraries and files
from crewai import Task
from agents import financial_analyst, verifier, investment_advisor, risk_assessor

## Creating a task to analyze the financial document
analyze_financial_document = Task(
    description="Analyze the provided financial document. Extract key financial metrics, identify trends, and summarize the overall financial health of the company.",
    expected_output="A detailed analysis of the financial document, including key metrics, trends, and a summary of the company's financial health.",
    agent=financial_analyst,
)

## Creating a task to verify the document
verification_task = Task(
    description="Verify the provided document to ensure it is a valid and authentic financial report. Check for any inconsistencies or red flags.",
    expected_output="A verification report stating whether the document is a valid financial report and highlighting any potential issues.",
    agent=verifier,
)

## Creating an investment analysis task
investment_analysis_task = Task(
    description="Based on the financial analysis, provide investment recommendations. Suggest potential investment strategies and products.",
    expected_output="A list of investment recommendations with justifications. Include potential risks and rewards for each recommendation.",
    agent=investment_advisor,
)

## Creating a risk assessment task
risk_assessment_task = Task(
    description="Conduct a thorough risk assessment of the company based on the financial document. Identify potential financial, market, and operational risks.",
    expected_output="A comprehensive risk assessment report detailing potential risks and their potential impact. Provide recommendations for risk mitigation.",
    agent=risk_assessor,
)