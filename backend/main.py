from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from tax_engine import calculate_tax
from pydantic import BaseModel, Field
from local_ai import ask_ai_with_context

app = FastAPI()

# Mount static folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates setup
templates = Jinja2Templates(directory="templates")

# Store last tax calculation
last_tax_context = ""

# -----------------------------
# Homepage (THIS LOADS WEBSITE)
# -----------------------------
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


# -----------------------------
# Tax Input Model
# -----------------------------
class TaxInput(BaseModel):
    salary: float = Field(gt=0, description="Salary must be positive")
    deduction_80c: float = Field(ge=0, description="Cannot be negative")
    deduction_80d: float = Field(ge=0, description="Cannot be negative")


# -----------------------------
# Tax Calculation API
# -----------------------------
@app.post("/calculate-tax")
def calculate_tax_api(data: TaxInput):
    global last_tax_context

    result = calculate_tax(
        data.salary,
        data.deduction_80c,
        data.deduction_80d
    )

    # Save context for AI
    last_tax_context = f"""
    Salary: {data.salary}
    80C Deduction: {data.deduction_80c}
    80D Deduction: {data.deduction_80d}
    Old Tax: {result['old_tax']}
    New Tax: {result['new_tax']}
    Recommended Regime: {result['recommended']}
    """

    return result

@app.get("/ask-ai")
def chat_with_ai(question: str, model: str = "phi3:mini"):
    global last_tax_context

    if last_tax_context == "":
        return {"response": "Please calculate your tax first so I can give personalized advice."}

    answer = ask_ai_with_context(question, last_tax_context, model)
    return {"response": answer}