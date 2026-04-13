from pydantic import BaseModel
from typing import List
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
load_dotenv()
model =  ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-120b",
)

def generate_pseudo(state):
    requirement = state["requirement"]

    response = model.invoke(
        f"Generate clear structured pseudo code for: {requirement}"
    )

    pseudo = response.content

    print("\n==============================")
    print(" GENERATED PSEUDO CODE")
    print("==============================\n")
    print(pseudo)
    print("\n==============================\n")

    return {"pseudo_code": pseudo}


def human_approval(state):
    decision = input("\nApprove pseudo code? (yes/no): ")
    approved = decision.lower() == "yes"
    return {"approved": approved}


def generate_python(state):
    pseudo = state["pseudo_code"]

    response = model.invoke(
        f"Convert this pseudo code into clean Python code:\n\n{pseudo}"
    )

    python_code = response.content

    print("\n==============================")
    print(" GENERATED PYTHON CODE")
    print("==============================\n")
    print(python_code)
    print("\n==============================\n")

    return {"python_code": python_code}
