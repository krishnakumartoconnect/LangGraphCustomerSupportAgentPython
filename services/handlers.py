from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from models.state import State

llm = ChatOpenAI(temperature=0)

class SupportHandlers:

    @staticmethod
    def categorize(state: State) -> State:
        prompt = ChatPromptTemplate.from_template(
            "Categorize the following customer query into one of these categories: Technical, Billing, General. Query: {query}"
        )
        chain = prompt | llm
        category = chain.invoke({"query": state["query"]}).content.strip()
        return {"category": category}

    @staticmethod
    def analyze_sentiment(state: State) -> State:
        prompt = ChatPromptTemplate.from_template(
            "Analyze the sentiment of the following customer query. Respond with either 'Positive', 'Neutral', or 'Negative'. Query: {query}"
        )
        chain = prompt | llm
        sentiment = chain.invoke({"query": state["query"]}).content.strip()
        return {"sentiment": sentiment}

    @staticmethod
    def handle_technical(state: State) -> State:
        prompt = ChatPromptTemplate.from_template(
            "Provide a technical support response to the following query: {query}"
        )
        chain = prompt | llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        return {"response": response}

    @staticmethod
    def handle_billing(state: State) -> State:
        prompt = ChatPromptTemplate.from_template(
            "Provide a billing support response to the following query: {query}"
        )
        chain = prompt | llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        return {"response": response}

    @staticmethod
    def handle_general(state: State) -> State:
        prompt = ChatPromptTemplate.from_template(
            "Provide a general support response to the following query: {query}"
        )
        chain = prompt | llm
        response = chain.invoke({"query": state["query"]}).content.strip()
        return {"response": response}

    @staticmethod
    def escalate(state: State) -> State:
        return {
            "response": "This query has been escalated to a human agent due to its negative sentiment."
        }

    @staticmethod
    def route_query(state: State) -> str:
        if state["sentiment"] == "Negative":
            return "escalate"
        elif state["category"] == "Technical":
            return "handle_technical"
        elif state["category"] == "Billing":
            return "handle_billing"
        else:
            return "handle_general"
