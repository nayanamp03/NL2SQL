import google.generativeai as genai
import os

# Ensure the API key is set properly
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Initialize the Gemini model (choose the latest for best performance)
model = genai.GenerativeModel('models/gemini-1.5-pro-latest')

# Function to convert natural language to SQL
def text_to_sql(prompt):
    try:
        print(f"Generating SQL for: {prompt}")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print("Error generating SQL query:", e)
        return "ERROR: Unable to generate query."

# Debug: Ensure everything is working
if __name__ == "__main__":
    print("Available Models:", [m.name for m in genai.list_models()])
    user_input = input("Enter your query: ")
    sql_query = text_to_sql(user_input)
    print("Generated SQL Query:\n", sql_query)
