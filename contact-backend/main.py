from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class ContactForm(BaseModel):
    name: str
    email: str
    phone: int
    subject: str
    message: str

@app.post("/users")
def submit_contact(data: ContactForm):
    print("New Contact Form Submission:")
    print(data)

    return {
        "message": "Form submitted successfully"
    }
