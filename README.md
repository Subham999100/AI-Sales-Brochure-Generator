AI Sales Brochure Generator

This project generates a sales brochure from a company website using AI.

The application takes a website URL, collects information from important pages, and creates a professional brochure using the Groq Llama model.

Technologies Used

Python

FastAPI

Streamlit

Groq API

BeautifulSoup

Requests

How to Run

1. Clone the repository.

git clone https://github.com/Subham999100/AI-Sales-Brochure-Generator.git

2. Create and activate a virtual environment.

python -m venv venv

Windows

venv\Scripts\activate

3. Install the required packages.

pip install -r backend/requirements.txt

pip install -r frontend/requirements.txt

4. Create a `.env` file in the project folder.

Example

GROQ_API_KEY=your_api_key

5. Start the backend.

cd backend

uvicorn app:app --reload

6. Open another terminal and start the frontend.

cd frontend

streamlit run app.py

How it Works

Enter a company website URL in the Streamlit application.

The frontend sends the URL to the FastAPI backend.

The backend scrapes the website, extracts useful content, and uses the Groq Llama model to generate a sales brochure.

The generated brochure is displayed in the Streamlit application.

Future Improvements

PDF download

Company logo extraction

Docker support

Cloud deployment

Author

Subham Patnaik

GitHub

https://github.com/Subham999100

---

## ⭐ If you found this project useful, consider giving it a star!
